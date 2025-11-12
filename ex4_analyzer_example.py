"""
Example usage of the EX4 Disassembler

This script demonstrates how to use the EX4 disassembler programmatically
"""

from ex4_disassembler import EX4Disassembler
import os


def example_basic_analysis(ex4_file: str):
    """
    Example 1: Basic analysis of an EX4 file
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 1: Basic Analysis")
    print("=" * 80)
    
    try:
        # Create disassembler instance
        disasm = EX4Disassembler(ex4_file)
        
        # Perform analysis
        report = disasm.analyze()
        
        # Print summary
        disasm.print_summary()
        
        return report
    
    except FileNotFoundError:
        print(f"[!] File not found: {ex4_file}")
        print("[*] Please provide a valid EX4 file path")
        return None
    except Exception as e:
        print(f"[!] Error during analysis: {e}")
        return None


def example_export_results(ex4_file: str):
    """
    Example 2: Export analysis results to files
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 2: Export Results")
    print("=" * 80)
    
    try:
        disasm = EX4Disassembler(ex4_file)
        disasm.analyze()
        
        # Export to JSON
        json_output = ex4_file.replace('.ex4', '_analysis.json')
        disasm.export_to_json(json_output)
        
        # Export to text
        text_output = ex4_file.replace('.ex4', '_analysis.txt')
        disasm.export_to_text(text_output)
        
        print(f"\n[+] Analysis complete!")
        print(f"[+] JSON report: {json_output}")
        print(f"[+] Text report: {text_output}")
        
    except Exception as e:
        print(f"[!] Error: {e}")


def example_extract_strings(ex4_file: str):
    """
    Example 3: Extract and analyze strings
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 3: String Extraction")
    print("=" * 80)
    
    try:
        disasm = EX4Disassembler(ex4_file)
        disasm.analyze()
        
        print(f"\n[+] Found {len(disasm.strings)} strings in the file")
        print("\nFirst 20 strings:")
        print("-" * 80)
        
        for i, string in enumerate(disasm.strings[:20], 1):
            print(f"{i:3d}. [{string.offset:08X}] {string.value[:60]}")
        
        # Analyze string patterns
        print("\n[*] String Analysis:")
        
        # Find potential function names
        func_keywords = ['On', 'Order', 'Account', 'Symbol', 'Time', 'Price']
        potential_functions = []
        
        for string in disasm.strings:
            for keyword in func_keywords:
                if keyword in string.value and len(string.value) < 30:
                    potential_functions.append(string.value)
                    break
        
        if potential_functions:
            print(f"\n[+] Potential function names found: {len(potential_functions)}")
            for func in potential_functions[:10]:
                print(f"  - {func}")
        
        # Find potential error messages
        error_keywords = ['error', 'fail', 'invalid', 'cannot', 'unable']
        error_messages = []
        
        for string in disasm.strings:
            for keyword in error_keywords:
                if keyword.lower() in string.value.lower():
                    error_messages.append(string.value)
                    break
        
        if error_messages:
            print(f"\n[+] Potential error messages found: {len(error_messages)}")
            for msg in error_messages[:5]:
                print(f"  - {msg}")
        
    except Exception as e:
        print(f"[!] Error: {e}")


def example_disassemble_section(ex4_file: str):
    """
    Example 4: Disassemble a specific code section
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 4: Code Disassembly")
    print("=" * 80)
    
    try:
        disasm = EX4Disassembler(ex4_file)
        disasm.analyze()
        
        # Disassemble first 256 bytes after header
        offset = 0x200  # Start after typical header size
        size = 256
        
        print(f"\n[*] Disassembling {size} bytes from offset {hex(offset)}")
        print("-" * 80)
        
        instructions = disasm.disassemble_section(offset, size)
        
        for addr, opcode, instruction in instructions[:20]:  # Show first 20 instructions
            print(f"{addr:08X}  {opcode:6s}  {instruction}")
        
        print(f"\n[+] Total instructions: {len(instructions)}")
        
    except Exception as e:
        print(f"[!] Error: {e}")


def example_compare_files(ex4_file1: str, ex4_file2: str):
    """
    Example 5: Compare two EX4 files
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 5: File Comparison")
    print("=" * 80)
    
    try:
        print(f"\n[*] Analyzing first file: {ex4_file1}")
        disasm1 = EX4Disassembler(ex4_file1)
        disasm1.analyze()
        
        print(f"\n[*] Analyzing second file: {ex4_file2}")
        disasm2 = EX4Disassembler(ex4_file2)
        disasm2.analyze()
        
        print("\n" + "-" * 80)
        print("COMPARISON RESULTS")
        print("-" * 80)
        
        # Compare file sizes
        print(f"\nFile Sizes:")
        print(f"  File 1: {disasm1.file_size:,} bytes")
        print(f"  File 2: {disasm2.file_size:,} bytes")
        print(f"  Difference: {abs(disasm1.file_size - disasm2.file_size):,} bytes")
        
        # Compare headers
        print(f"\nHeaders:")
        print(f"  File 1 Name: {disasm1.header.name}")
        print(f"  File 2 Name: {disasm2.header.name}")
        print(f"  File 1 Build: {disasm1.header.build}")
        print(f"  File 2 Build: {disasm2.header.build}")
        
        # Compare strings
        print(f"\nStrings:")
        print(f"  File 1: {len(disasm1.strings)} strings")
        print(f"  File 2: {len(disasm2.strings)} strings")
        
        # Find common strings
        strings1 = set(s.value for s in disasm1.strings)
        strings2 = set(s.value for s in disasm2.strings)
        common = strings1.intersection(strings2)
        unique1 = strings1 - strings2
        unique2 = strings2 - strings1
        
        print(f"  Common strings: {len(common)}")
        print(f"  Unique to file 1: {len(unique1)}")
        print(f"  Unique to file 2: {len(unique2)}")
        
        # Compare functions
        print(f"\nFunctions:")
        print(f"  File 1: {len(disasm1.functions)} functions")
        print(f"  File 2: {len(disasm2.functions)} functions")
        
    except Exception as e:
        print(f"[!] Error: {e}")


def create_sample_ex4():
    """
    Create a sample EX4-like file for testing
    """
    print("\n[*] Creating sample EX4 file for testing...")
    
    sample_data = bytearray()
    
    # Add EX4 signature
    sample_data.extend(b'EX')  # Signature
    sample_data.extend(struct.pack('<I', 1090))  # Version
    sample_data.extend(b'Copyright 2024 Sample EA\x00'.ljust(64, b'\x00'))
    sample_data.extend(b'SampleExpertAdvisor\x00'.ljust(64, b'\x00'))
    sample_data.extend(struct.pack('<I', 1234))  # Build
    
    import time
    sample_data.extend(struct.pack('<I', int(time.time())))  # Compile time
    sample_data.extend(struct.pack('<I', 0x00000001))  # Flags
    
    # Add some sample strings
    sample_strings = [
        b'OnInit\x00',
        b'OnTick\x00',
        b'OrderSend\x00',
        b'OrderClose\x00',
        b'Print\x00',
        b'Alert\x00',
        b'EA initialized successfully\x00',
        b'Error opening order\x00',
        b'EURUSD\x00',
        b'GBPUSD\x00',
    ]
    
    for s in sample_strings:
        sample_data.extend(s)
        sample_data.extend(b'\x00' * 10)  # Padding
    
    # Add some random code-like data
    import random
    for _ in range(1000):
        sample_data.append(random.randint(0, 255))
    
    # Write to file
    sample_file = '/vercel/sandbox/sample_expert.ex4'
    with open(sample_file, 'wb') as f:
        f.write(sample_data)
    
    print(f"[+] Sample EX4 file created: {sample_file}")
    return sample_file


def main():
    """
    Main function to run all examples
    """
    print("\n" + "=" * 80)
    print("EX4 DISASSEMBLER - USAGE EXAMPLES")
    print("=" * 80)
    
    # Check if user provided an EX4 file
    import sys
    
    if len(sys.argv) > 1:
        ex4_file = sys.argv[1]
        
        if not os.path.exists(ex4_file):
            print(f"[!] File not found: {ex4_file}")
            print("[*] Creating a sample EX4 file for demonstration...")
            ex4_file = create_sample_ex4()
    else:
        print("[*] No EX4 file provided. Creating a sample file...")
        ex4_file = create_sample_ex4()
    
    # Run examples
    example_basic_analysis(ex4_file)
    example_extract_strings(ex4_file)
    example_disassemble_section(ex4_file)
    example_export_results(ex4_file)
    
    # If you have two files to compare
    # example_compare_files('file1.ex4', 'file2.ex4')
    
    print("\n" + "=" * 80)
    print("EXAMPLES COMPLETED")
    print("=" * 80)
    print("\nFor more information, run:")
    print("  python ex4_disassembler.py --help")
    print("\nCommand-line usage:")
    print("  python ex4_disassembler.py analyze <file.ex4>")
    print("  python ex4_disassembler.py analyze <file.ex4> --json output.json")
    print("  python ex4_disassembler.py disasm <file.ex4> --offset 0x200 --size 256")
    print()


if __name__ == '__main__':
    import struct
    main()
