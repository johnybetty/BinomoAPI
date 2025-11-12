# EX4 File Disassembler and Analyzer

A comprehensive Python tool for analyzing and disassembling MetaTrader 4 EX4 (Expert Advisor) compiled files.

## 🎯 Features

- **Header Parsing**: Extract metadata from EX4 file headers
- **String Extraction**: Find and extract all readable strings
- **Function Identification**: Identify MQL4 functions and entry points
- **Code Disassembly**: Basic disassembly of bytecode sections
- **Multiple Export Formats**: JSON and text report generation
- **File Comparison**: Compare two EX4 files side-by-side
- **Command-line Interface**: Easy-to-use CLI for quick analysis
- **Python API**: Programmatic access for integration

## 📋 Requirements

```bash
Python 3.7+
```

No external dependencies required - uses only Python standard library!

## 🚀 Installation

Simply copy the `ex4_disassembler.py` file to your project directory:

```bash
# Clone or download the file
wget https://raw.githubusercontent.com/your-repo/ex4_disassembler.py

# Or copy it directly
cp ex4_disassembler.py /your/project/path/
```

## 💻 Usage

### Command-Line Interface

#### 1. Basic Analysis

```bash
# Analyze an EX4 file and print summary
python ex4_disassembler.py analyze myexpert.ex4

# Analyze with explicit summary
python ex4_disassembler.py analyze myexpert.ex4 --summary
```

#### 2. Export to JSON

```bash
# Export analysis results to JSON
python ex4_disassembler.py analyze myexpert.ex4 --json output.json
```

#### 3. Export to Text

```bash
# Export analysis results to text file
python ex4_disassembler.py analyze myexpert.ex4 --text output.txt
```

#### 4. Export to Both Formats

```bash
# Export to both JSON and text
python ex4_disassembler.py analyze myexpert.ex4 --json output.json --text output.txt
```

#### 5. Disassemble Code Section

```bash
# Disassemble 256 bytes starting at offset 0x1000
python ex4_disassembler.py disasm myexpert.ex4 --offset 0x1000 --size 256

# Using decimal offset
python ex4_disassembler.py disasm myexpert.ex4 --offset 4096 --size 512
```

### Python API

#### Example 1: Basic Analysis

```python
from ex4_disassembler import EX4Disassembler

# Create disassembler instance
disasm = EX4Disassembler('myexpert.ex4')

# Perform analysis
report = disasm.analyze()

# Print summary to console
disasm.print_summary()
```

#### Example 2: Extract Strings

```python
from ex4_disassembler import EX4Disassembler

disasm = EX4Disassembler('myexpert.ex4')
disasm.analyze()

# Access extracted strings
for string in disasm.strings:
    print(f"[{hex(string.offset)}] {string.value}")

# Filter strings by content
function_strings = [s for s in disasm.strings if 'Order' in s.value]
print(f"Found {len(function_strings)} order-related strings")
```

#### Example 3: Identify Functions

```python
from ex4_disassembler import EX4Disassembler

disasm = EX4Disassembler('myexpert.ex4')
disasm.analyze()

# Access identified functions
for func in disasm.functions:
    print(f"Function: {func.name}")
    print(f"  Offset: {hex(func.offset)}")
    print(f"  Size: {func.size}")
```

#### Example 4: Disassemble Code

```python
from ex4_disassembler import EX4Disassembler

disasm = EX4Disassembler('myexpert.ex4')
disasm.analyze()

# Disassemble a section
instructions = disasm.disassemble_section(offset=0x1000, size=256)

for addr, opcode, instruction in instructions:
    print(f"{hex(addr):10s}  {opcode:6s}  {instruction}")
```

#### Example 5: Export Results

```python
from ex4_disassembler import EX4Disassembler

disasm = EX4Disassembler('myexpert.ex4')
disasm.analyze()

# Export to JSON
disasm.export_to_json('analysis.json')

# Export to text
disasm.export_to_text('analysis.txt')
```

#### Example 6: Access Header Information

```python
from ex4_disassembler import EX4Disassembler

disasm = EX4Disassembler('myexpert.ex4')
disasm.analyze()

# Access header data
header = disasm.header
print(f"EA Name: {header.name}")
print(f"Version: {header.version}")
print(f"Build: {header.build}")
print(f"Copyright: {header.copyright}")
print(f"Compiled: {header.compile_time}")
```

#### Example 7: Compare Two Files

```python
from ex4_disassembler import EX4Disassembler

# Analyze both files
disasm1 = EX4Disassembler('version1.ex4')
disasm1.analyze()

disasm2 = EX4Disassembler('version2.ex4')
disasm2.analyze()

# Compare
print(f"File 1: {len(disasm1.strings)} strings, {len(disasm1.functions)} functions")
print(f"File 2: {len(disasm2.strings)} strings, {len(disasm2.functions)} functions")

# Find common strings
strings1 = set(s.value for s in disasm1.strings)
strings2 = set(s.value for s in disasm2.strings)
common = strings1.intersection(strings2)
print(f"Common strings: {len(common)}")
```

## 📊 Output Formats

### JSON Output Structure

```json
{
  "file_info": {
    "path": "/path/to/file.ex4",
    "size": 12345,
    "analysis_time": "2024-11-12T10:30:00"
  },
  "header": {
    "signature": "0x5845",
    "version": 1090,
    "copyright": "Copyright 2024",
    "name": "MyExpertAdvisor",
    "build": 1234,
    "compile_time": "2024-11-12T08:00:00",
    "flags": "0x1"
  },
  "statistics": {
    "total_strings": 150,
    "total_functions": 25
  },
  "strings": [
    {
      "offset": "0x100",
      "value": "OnInit",
      "length": 6
    }
  ],
  "functions": [
    {
      "name": "OnInit",
      "offset": "0x100",
      "size": 0,
      "parameters": [],
      "return_type": "unknown"
    }
  ]
}
```

### Text Output Structure

```
================================================================================
EX4 FILE ANALYSIS REPORT
================================================================================

FILE INFORMATION:
--------------------------------------------------------------------------------
path                : /path/to/file.ex4
size                : 12345
analysis_time       : 2024-11-12T10:30:00

HEADER INFORMATION:
--------------------------------------------------------------------------------
signature           : 0x5845
version             : 1090
copyright           : Copyright 2024
name                : MyExpertAdvisor
build               : 1234
compile_time        : 2024-11-12T08:00:00
flags               : 0x1

STATISTICS:
--------------------------------------------------------------------------------
total_strings       : 150
total_functions     : 25

IDENTIFIED FUNCTIONS:
--------------------------------------------------------------------------------
Function: OnInit
  Offset: 0x100
  Size: 0

EXTRACTED STRINGS (First 50):
--------------------------------------------------------------------------------
[0x100] OnInit
[0x110] OnTick
[0x120] OrderSend
```

## 🔍 Understanding EX4 Files

### File Structure

EX4 files are compiled MetaTrader 4 Expert Advisors with the following structure:

1. **Header** (first ~200 bytes)
   - Signature (0x5845 = 'EX')
   - Version information
   - Copyright string
   - EA name
   - Build number
   - Compilation timestamp
   - Flags

2. **String Table**
   - Null-terminated strings
   - Function names
   - Error messages
   - Symbol names

3. **Code Section**
   - Compiled MQL4 bytecode
   - Function implementations
   - Entry points

4. **Data Section**
   - Constants
   - Global variables
   - Resources

### Common MQL4 Functions

The disassembler looks for these common MQL4 functions:

**Event Handlers:**
- `OnInit()` - Initialization
- `OnDeinit()` - Deinitialization
- `OnTick()` - New tick event
- `OnStart()` - Start function
- `OnCalculate()` - Indicator calculation

**Trading Functions:**
- `OrderSend()` - Open order
- `OrderClose()` - Close order
- `OrderModify()` - Modify order
- `OrderSelect()` - Select order

**Technical Indicators:**
- `iMA()` - Moving Average
- `iRSI()` - Relative Strength Index
- `iMACD()` - MACD
- `iStochastic()` - Stochastic
- `iBands()` - Bollinger Bands

**Utility Functions:**
- `Print()` - Print to log
- `Alert()` - Show alert
- `Comment()` - Display comment

## 🛠️ Advanced Usage

### Custom String Filtering

```python
from ex4_disassembler import EX4Disassembler

disasm = EX4Disassembler('myexpert.ex4')
disasm.analyze()

# Find all error messages
errors = [s for s in disasm.strings if 'error' in s.value.lower()]

# Find all symbol references
symbols = [s for s in disasm.strings if any(pair in s.value for pair in ['EUR', 'USD', 'GBP', 'JPY'])]

# Find potential API calls
api_calls = [s for s in disasm.strings if s.value.startswith('Order') or s.value.startswith('Account')]
```

### Batch Processing

```python
import os
from ex4_disassembler import EX4Disassembler

# Process all EX4 files in a directory
ex4_dir = '/path/to/ex4/files'
results = []

for filename in os.listdir(ex4_dir):
    if filename.endswith('.ex4'):
        filepath = os.path.join(ex4_dir, filename)
        
        try:
            disasm = EX4Disassembler(filepath)
            report = disasm.analyze()
            results.append({
                'file': filename,
                'strings': len(disasm.strings),
                'functions': len(disasm.functions),
                'size': disasm.file_size
            })
        except Exception as e:
            print(f"Error processing {filename}: {e}")

# Print summary
for result in results:
    print(f"{result['file']}: {result['strings']} strings, {result['functions']} functions")
```

### Integration with IDA Pro

While this tool provides basic disassembly, for advanced analysis you can:

1. Use this tool to extract metadata and strings
2. Export the analysis to JSON
3. Import the JSON into IDA Pro using a Python script
4. Use the extracted information to annotate the IDA database

Example IDA Pro integration script:

```python
# ida_import.py - Run this in IDA Pro
import json
import idaapi

# Load analysis from our tool
with open('analysis.json', 'r') as f:
    analysis = json.load(f)

# Add comments for strings
for string in analysis['strings']:
    offset = int(string['offset'], 16)
    value = string['value']
    idaapi.set_cmt(offset, value, 0)

# Add function names
for func in analysis['functions']:
    offset = int(func['offset'], 16)
    name = func['name']
    idaapi.set_name(offset, name, idaapi.SN_NOWARN)
```

## 🔒 Security Considerations

### Ethical Usage

This tool is intended for:
- ✅ Analyzing your own EX4 files
- ✅ Security research and education
- ✅ Debugging and troubleshooting
- ✅ Reverse engineering for compatibility

**Do NOT use for:**
- ❌ Stealing proprietary code
- ❌ Bypassing license protection
- ❌ Unauthorized modification
- ❌ Copyright infringement

### Legal Notice

Always respect intellectual property rights and software licenses. Reverse engineering may be restricted by:
- Software license agreements
- Local laws and regulations
- Terms of service

Consult with legal counsel before reverse engineering commercial software.

## 🐛 Troubleshooting

### Common Issues

**Issue: "File too small to be a valid EX4 file"**
```
Solution: Ensure the file is a valid EX4 file and not corrupted
```

**Issue: "Invalid signature"**
```
Solution: The file may be encrypted or obfuscated. Some EX4 files use
custom protection that modifies the standard structure.
```

**Issue: "No strings found"**
```
Solution: The EX4 file may be packed or encrypted. Try analyzing
different sections of the file.
```

**Issue: "Incorrect function identification"**
```
Solution: Function identification is heuristic-based. Manual verification
is recommended for critical analysis.
```

## 📈 Limitations

Current limitations of this tool:

1. **Basic Disassembly**: Provides simplified disassembly. For detailed analysis, use IDA Pro or Ghidra
2. **Encrypted Files**: Cannot analyze encrypted or heavily obfuscated EX4 files
3. **Function Detection**: Heuristic-based, may miss some functions
4. **Opcode Coverage**: Limited opcode dictionary (can be extended)
5. **No Decompilation**: Does not decompile to MQL4 source code

## 🔮 Future Enhancements

Planned features:

- [ ] Enhanced opcode dictionary
- [ ] Control flow graph generation
- [ ] Cross-reference analysis
- [ ] Pattern matching for common algorithms
- [ ] Encryption detection
- [ ] Automatic function signature detection
- [ ] Integration with Ghidra
- [ ] Web-based interface
- [ ] Diff tool for version comparison

## 📚 Resources

### MetaTrader 4 Documentation
- [MQL4 Reference](https://docs.mql4.com/)
- [MetaTrader 4 Platform](https://www.metatrader4.com/)

### Reverse Engineering Tools
- [IDA Pro](https://hex-rays.com/ida-pro/)
- [Ghidra](https://ghidra-sre.org/)
- [Binary Ninja](https://binary.ninja/)
- [Radare2](https://rada.re/)

### Learning Resources
- [Reverse Engineering for Beginners](https://beginners.re/)
- [Practical Malware Analysis](https://practicalmalwareanalysis.com/)

## 🤝 Contributing

Contributions are welcome! Areas for improvement:

1. **Opcode Dictionary**: Add more MQL4 opcodes
2. **Pattern Recognition**: Improve function detection
3. **File Format**: Document EX4 structure better
4. **Testing**: Add test cases and sample files
5. **Documentation**: Improve examples and guides

## 📄 License

MIT License - See LICENSE file for details

## 👨‍💻 Author

Created by Blackbox AI

## 🙏 Acknowledgments

- MetaTrader 4 community
- Reverse engineering community
- Open-source contributors

## 📞 Support

For issues, questions, or contributions:
- Open an issue on GitHub
- Submit a pull request
- Contact via email

---

**Disclaimer**: This tool is provided for educational and research purposes only. Users are responsible for ensuring their use complies with applicable laws and regulations.
