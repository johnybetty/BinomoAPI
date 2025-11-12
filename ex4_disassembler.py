"""
EX4 File Disassembler and Analyzer
A Python tool for analyzing MetaTrader 4 EX4 (compiled Expert Advisor) files

This tool provides:
- EX4 file structure analysis
- Header parsing
- Metadata extraction
- Basic disassembly capabilities
- Export to various formats

Author: Blackbox AI
License: MIT
"""

import struct
import os
import sys
from typing import Dict, List, Tuple, Optional, BinaryIO
from dataclasses import dataclass
from datetime import datetime
import json


@dataclass
class EX4Header:
    """EX4 file header structure"""
    signature: int
    version: int
    copyright: str
    name: str
    build: int
    compile_time: datetime
    flags: int
    
    def to_dict(self) -> Dict:
        return {
            'signature': hex(self.signature),
            'version': self.version,
            'copyright': self.copyright,
            'name': self.name,
            'build': self.build,
            'compile_time': self.compile_time.isoformat() if self.compile_time else None,
            'flags': hex(self.flags)
        }


@dataclass
class EX4Function:
    """Represents a function in the EX4 file"""
    name: str
    offset: int
    size: int
    parameters: List[str]
    return_type: str
    
    def to_dict(self) -> Dict:
        return {
            'name': self.name,
            'offset': hex(self.offset),
            'size': self.size,
            'parameters': self.parameters,
            'return_type': self.return_type
        }


@dataclass
class EX4String:
    """String found in EX4 file"""
    offset: int
    value: str
    length: int
    
    def to_dict(self) -> Dict:
        return {
            'offset': hex(self.offset),
            'value': self.value,
            'length': self.length
        }


class EX4Disassembler:
    """
    Main class for disassembling EX4 files
    """
    
    # EX4 file signature
    EX4_SIGNATURE = 0x5845  # 'EX' in little-endian
    
    # MQL4 opcodes (simplified set)
    OPCODES = {
        0x00: 'NOP',
        0x01: 'PUSH',
        0x02: 'POP',
        0x03: 'ADD',
        0x04: 'SUB',
        0x05: 'MUL',
        0x06: 'DIV',
        0x07: 'MOD',
        0x08: 'AND',
        0x09: 'OR',
        0x0A: 'XOR',
        0x0B: 'NOT',
        0x0C: 'NEG',
        0x0D: 'INC',
        0x0E: 'DEC',
        0x0F: 'CMP',
        0x10: 'JMP',
        0x11: 'JZ',
        0x12: 'JNZ',
        0x13: 'CALL',
        0x14: 'RET',
        0x15: 'LOAD',
        0x16: 'STORE',
    }
    
    def __init__(self, filepath: str):
        """
        Initialize the disassembler with an EX4 file
        
        Args:
            filepath: Path to the EX4 file
        """
        self.filepath = filepath
        self.file_size = 0
        self.header: Optional[EX4Header] = None
        self.functions: List[EX4Function] = []
        self.strings: List[EX4String] = []
        self.raw_data: bytes = b''
        
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"EX4 file not found: {filepath}")
        
        self.file_size = os.path.getsize(filepath)
        
    def analyze(self) -> Dict:
        """
        Perform complete analysis of the EX4 file
        
        Returns:
            Dictionary containing all analysis results
        """
        print(f"[*] Analyzing EX4 file: {self.filepath}")
        print(f"[*] File size: {self.file_size} bytes")
        
        with open(self.filepath, 'rb') as f:
            self.raw_data = f.read()
        
        # Parse header
        self.header = self._parse_header()
        print(f"[+] Header parsed successfully")
        
        # Extract strings
        self.strings = self._extract_strings()
        print(f"[+] Found {len(self.strings)} strings")
        
        # Identify functions
        self.functions = self._identify_functions()
        print(f"[+] Identified {len(self.functions)} functions")
        
        return self._generate_report()
    
    def _parse_header(self) -> EX4Header:
        """
        Parse the EX4 file header
        
        Returns:
            EX4Header object
        """
        if len(self.raw_data) < 64:
            raise ValueError("File too small to be a valid EX4 file")
        
        # Read signature (first 2 bytes)
        signature = struct.unpack('<H', self.raw_data[0:2])[0]
        
        # Read version
        version = struct.unpack('<I', self.raw_data[2:6])[0]
        
        # Read copyright string (offset 6, max 64 bytes)
        copyright_end = self.raw_data.find(b'\x00', 6, 70)
        if copyright_end == -1:
            copyright_end = 70
        copyright = self.raw_data[6:copyright_end].decode('latin-1', errors='ignore')
        
        # Read name string
        name_start = 70
        name_end = self.raw_data.find(b'\x00', name_start, name_start + 64)
        if name_end == -1:
            name_end = name_start + 64
        name = self.raw_data[name_start:name_end].decode('latin-1', errors='ignore')
        
        # Read build number
        build = struct.unpack('<I', self.raw_data[134:138])[0] if len(self.raw_data) >= 138 else 0
        
        # Read compile time (Unix timestamp)
        compile_timestamp = struct.unpack('<I', self.raw_data[138:142])[0] if len(self.raw_data) >= 142 else 0
        compile_time = datetime.fromtimestamp(compile_timestamp) if compile_timestamp > 0 else None
        
        # Read flags
        flags = struct.unpack('<I', self.raw_data[142:146])[0] if len(self.raw_data) >= 146 else 0
        
        return EX4Header(
            signature=signature,
            version=version,
            copyright=copyright,
            name=name,
            build=build,
            compile_time=compile_time,
            flags=flags
        )
    
    def _extract_strings(self) -> List[EX4String]:
        """
        Extract all readable strings from the EX4 file
        
        Returns:
            List of EX4String objects
        """
        strings = []
        min_length = 4  # Minimum string length to consider
        current_string = b''
        start_offset = 0
        
        for i, byte in enumerate(self.raw_data):
            if 32 <= byte <= 126:  # Printable ASCII
                if not current_string:
                    start_offset = i
                current_string += bytes([byte])
            else:
                if len(current_string) >= min_length:
                    try:
                        decoded = current_string.decode('ascii')
                        strings.append(EX4String(
                            offset=start_offset,
                            value=decoded,
                            length=len(current_string)
                        ))
                    except:
                        pass
                current_string = b''
        
        return strings
    
    def _identify_functions(self) -> List[EX4Function]:
        """
        Identify functions in the EX4 file
        
        Returns:
            List of EX4Function objects
        """
        functions = []
        
        # Common MQL4 function patterns
        common_functions = [
            'OnInit', 'OnDeinit', 'OnTick', 'OnStart', 'OnCalculate',
            'OrderSend', 'OrderClose', 'OrderModify', 'OrderSelect',
            'iMA', 'iRSI', 'iMACD', 'iStochastic', 'iBands',
            'Print', 'Alert', 'Comment'
        ]
        
        # Search for function names in strings
        for string in self.strings:
            for func_name in common_functions:
                if func_name.lower() in string.value.lower():
                    functions.append(EX4Function(
                        name=func_name,
                        offset=string.offset,
                        size=0,  # Size unknown without full disassembly
                        parameters=[],
                        return_type='unknown'
                    ))
        
        return functions
    
    def disassemble_section(self, offset: int, size: int) -> List[Tuple[int, str, str]]:
        """
        Disassemble a section of code
        
        Args:
            offset: Starting offset
            size: Number of bytes to disassemble
            
        Returns:
            List of tuples (offset, opcode, instruction)
        """
        instructions = []
        current_offset = offset
        end_offset = min(offset + size, len(self.raw_data))
        
        while current_offset < end_offset:
            if current_offset >= len(self.raw_data):
                break
                
            opcode = self.raw_data[current_offset]
            mnemonic = self.OPCODES.get(opcode, f'UNKNOWN_{hex(opcode)}')
            
            # Simple instruction format
            instruction = f"{mnemonic}"
            
            # Add operand if applicable
            if current_offset + 1 < len(self.raw_data):
                operand = self.raw_data[current_offset + 1]
                instruction += f" 0x{operand:02X}"
            
            instructions.append((current_offset, hex(opcode), instruction))
            current_offset += 2  # Simplified: assume 2-byte instructions
        
        return instructions
    
    def _generate_report(self) -> Dict:
        """
        Generate a comprehensive analysis report
        
        Returns:
            Dictionary containing all analysis data
        """
        return {
            'file_info': {
                'path': self.filepath,
                'size': self.file_size,
                'analysis_time': datetime.now().isoformat()
            },
            'header': self.header.to_dict() if self.header else {},
            'statistics': {
                'total_strings': len(self.strings),
                'total_functions': len(self.functions),
            },
            'strings': [s.to_dict() for s in self.strings[:50]],  # Limit to first 50
            'functions': [f.to_dict() for f in self.functions],
        }
    
    def export_to_json(self, output_path: str):
        """
        Export analysis results to JSON file
        
        Args:
            output_path: Path to output JSON file
        """
        report = self._generate_report()
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        print(f"[+] Report exported to: {output_path}")
    
    def export_to_text(self, output_path: str):
        """
        Export analysis results to text file
        
        Args:
            output_path: Path to output text file
        """
        report = self._generate_report()
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write("=" * 80 + "\n")
            f.write("EX4 FILE ANALYSIS REPORT\n")
            f.write("=" * 80 + "\n\n")
            
            # File info
            f.write("FILE INFORMATION:\n")
            f.write("-" * 80 + "\n")
            for key, value in report['file_info'].items():
                f.write(f"{key:20s}: {value}\n")
            f.write("\n")
            
            # Header
            if report['header']:
                f.write("HEADER INFORMATION:\n")
                f.write("-" * 80 + "\n")
                for key, value in report['header'].items():
                    f.write(f"{key:20s}: {value}\n")
                f.write("\n")
            
            # Statistics
            f.write("STATISTICS:\n")
            f.write("-" * 80 + "\n")
            for key, value in report['statistics'].items():
                f.write(f"{key:20s}: {value}\n")
            f.write("\n")
            
            # Functions
            if report['functions']:
                f.write("IDENTIFIED FUNCTIONS:\n")
                f.write("-" * 80 + "\n")
                for func in report['functions']:
                    f.write(f"Function: {func['name']}\n")
                    f.write(f"  Offset: {func['offset']}\n")
                    f.write(f"  Size: {func['size']}\n")
                    f.write("\n")
            
            # Strings
            if report['strings']:
                f.write("EXTRACTED STRINGS (First 50):\n")
                f.write("-" * 80 + "\n")
                for string in report['strings']:
                    f.write(f"[{string['offset']}] {string['value']}\n")
        
        print(f"[+] Report exported to: {output_path}")
    
    def print_summary(self):
        """Print a summary of the analysis to console"""
        if not self.header:
            print("[!] No analysis performed yet. Run analyze() first.")
            return
        
        print("\n" + "=" * 80)
        print("EX4 FILE ANALYSIS SUMMARY")
        print("=" * 80)
        print(f"\nFile: {self.filepath}")
        print(f"Size: {self.file_size} bytes")
        print(f"\nHeader Information:")
        print(f"  Name: {self.header.name}")
        print(f"  Version: {self.header.version}")
        print(f"  Build: {self.header.build}")
        print(f"  Copyright: {self.header.copyright}")
        if self.header.compile_time:
            print(f"  Compiled: {self.header.compile_time}")
        print(f"\nStatistics:")
        print(f"  Strings found: {len(self.strings)}")
        print(f"  Functions identified: {len(self.functions)}")
        
        if self.functions:
            print(f"\nIdentified Functions:")
            for func in self.functions[:10]:  # Show first 10
                print(f"  - {func.name} @ {hex(func.offset)}")
        
        print("\n" + "=" * 80)


def main():
    """Main entry point for command-line usage"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='EX4 File Disassembler and Analyzer',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Analyze an EX4 file
  python ex4_disassembler.py analyze myexpert.ex4
  
  # Export to JSON
  python ex4_disassembler.py analyze myexpert.ex4 --json output.json
  
  # Export to text
  python ex4_disassembler.py analyze myexpert.ex4 --text output.txt
  
  # Disassemble a specific section
  python ex4_disassembler.py disasm myexpert.ex4 --offset 0x1000 --size 256
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')
    
    # Analyze command
    analyze_parser = subparsers.add_parser('analyze', help='Analyze EX4 file')
    analyze_parser.add_argument('file', help='Path to EX4 file')
    analyze_parser.add_argument('--json', help='Export to JSON file')
    analyze_parser.add_argument('--text', help='Export to text file')
    analyze_parser.add_argument('--summary', action='store_true', help='Print summary to console')
    
    # Disassemble command
    disasm_parser = subparsers.add_parser('disasm', help='Disassemble code section')
    disasm_parser.add_argument('file', help='Path to EX4 file')
    disasm_parser.add_argument('--offset', type=lambda x: int(x, 0), required=True, 
                              help='Starting offset (hex or decimal)')
    disasm_parser.add_argument('--size', type=int, required=True, 
                              help='Number of bytes to disassemble')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    try:
        disassembler = EX4Disassembler(args.file)
        
        if args.command == 'analyze':
            disassembler.analyze()
            
            if args.json:
                disassembler.export_to_json(args.json)
            
            if args.text:
                disassembler.export_to_text(args.text)
            
            if args.summary or (not args.json and not args.text):
                disassembler.print_summary()
        
        elif args.command == 'disasm':
            disassembler.analyze()  # Need to load file first
            instructions = disassembler.disassemble_section(args.offset, args.size)
            
            print(f"\nDisassembly of section at offset {hex(args.offset)}:")
            print("-" * 80)
            for offset, opcode, instruction in instructions:
                print(f"{hex(offset):10s}  {opcode:6s}  {instruction}")
    
    except Exception as e:
        print(f"[!] Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
