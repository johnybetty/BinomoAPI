# EX4 Disassembler - Quick Start Guide

## 🚀 5-Minute Quick Start

### Step 1: Get the Tool

```bash
# The tool is already in your directory
ls -la ex4_disassembler.py
```

### Step 2: Analyze Your First EX4 File

```bash
# Basic analysis
python3 ex4_disassembler.py analyze your_expert.ex4

# With summary output
python3 ex4_disassembler.py analyze your_expert.ex4 --summary
```

### Step 3: Export Results

```bash
# Export to JSON
python3 ex4_disassembler.py analyze your_expert.ex4 --json report.json

# Export to text
python3 ex4_disassembler.py analyze your_expert.ex4 --text report.txt

# Export to both
python3 ex4_disassembler.py analyze your_expert.ex4 --json report.json --text report.txt
```

### Step 4: Disassemble Code

```bash
# Disassemble 256 bytes from offset 0x200
python3 ex4_disassembler.py disasm your_expert.ex4 --offset 0x200 --size 256
```

## 📝 Python Script Usage

### Minimal Example

```python
from ex4_disassembler import EX4Disassembler

# Analyze file
disasm = EX4Disassembler('your_expert.ex4')
disasm.analyze()
disasm.print_summary()
```

### Complete Example

```python
from ex4_disassembler import EX4Disassembler

# Create analyzer
disasm = EX4Disassembler('your_expert.ex4')

# Perform analysis
report = disasm.analyze()

# Access results
print(f"EA Name: {disasm.header.name}")
print(f"Build: {disasm.header.build}")
print(f"Strings: {len(disasm.strings)}")
print(f"Functions: {len(disasm.functions)}")

# Export results
disasm.export_to_json('output.json')
disasm.export_to_text('output.txt')

# Print summary
disasm.print_summary()
```

## 🎯 Common Use Cases

### Use Case 1: Extract All Strings

```python
from ex4_disassembler import EX4Disassembler

disasm = EX4Disassembler('expert.ex4')
disasm.analyze()

# Print all strings
for s in disasm.strings:
    print(f"[{hex(s.offset)}] {s.value}")
```

### Use Case 2: Find Specific Functions

```python
from ex4_disassembler import EX4Disassembler

disasm = EX4Disassembler('expert.ex4')
disasm.analyze()

# Find trading functions
trading_funcs = [f for f in disasm.functions if 'Order' in f.name]
for func in trading_funcs:
    print(f"{func.name} at {hex(func.offset)}")
```

### Use Case 3: Compare Two Versions

```python
from ex4_disassembler import EX4Disassembler

# Analyze both versions
v1 = EX4Disassembler('expert_v1.ex4')
v1.analyze()

v2 = EX4Disassembler('expert_v2.ex4')
v2.analyze()

# Compare
print(f"Version 1: Build {v1.header.build}")
print(f"Version 2: Build {v2.header.build}")
print(f"Size difference: {v2.file_size - v1.file_size} bytes")
```

### Use Case 4: Batch Process Multiple Files

```python
import os
from ex4_disassembler import EX4Disassembler

# Process all EX4 files in directory
for filename in os.listdir('.'):
    if filename.endswith('.ex4'):
        print(f"\nAnalyzing {filename}...")
        disasm = EX4Disassembler(filename)
        disasm.analyze()
        disasm.export_to_json(f"{filename}.json")
```

## 🔍 What You Can Extract

### Header Information
- EA name
- Version number
- Build number
- Copyright information
- Compilation timestamp
- Flags and settings

### Strings
- Function names
- Error messages
- Symbol names (EURUSD, GBPUSD, etc.)
- User messages
- Configuration strings

### Functions
- Entry points (OnInit, OnTick, etc.)
- Trading functions (OrderSend, OrderClose, etc.)
- Indicator functions (iMA, iRSI, etc.)
- Utility functions (Print, Alert, etc.)

### Code
- Bytecode disassembly
- Instruction sequences
- Jump targets
- Call addresses

## 💡 Tips & Tricks

### Tip 1: Filter Meaningful Strings

```python
# Only show strings longer than 10 characters
long_strings = [s for s in disasm.strings if len(s.value) > 10]
```

### Tip 2: Find Error Messages

```python
# Find all error-related strings
errors = [s for s in disasm.strings if 'error' in s.value.lower()]
```

### Tip 3: Identify Trading Logic

```python
# Find order-related functions
order_funcs = [f for f in disasm.functions if 'Order' in f.name]
```

### Tip 4: Export for Further Analysis

```python
# Export to JSON for use with other tools
disasm.export_to_json('analysis.json')

# Then use with jq, Python, or other tools
# jq '.strings[] | select(.length > 10)' analysis.json
```

## 🐛 Troubleshooting

### Problem: File Not Found
```bash
# Check file exists
ls -la your_expert.ex4

# Use absolute path
python3 ex4_disassembler.py analyze /full/path/to/expert.ex4
```

### Problem: Permission Denied
```bash
# Check file permissions
chmod +r your_expert.ex4
```

### Problem: Invalid File
```bash
# Verify it's an EX4 file
file your_expert.ex4
hexdump -C your_expert.ex4 | head
```

## 📚 Next Steps

1. **Read the full documentation**: `EX4_DISASSEMBLER_README.md`
2. **Run examples**: `python3 ex4_analyzer_example.py`
3. **Explore the code**: Open `ex4_disassembler.py` in your editor
4. **Integrate with IDA Pro**: Use exported JSON in IDA scripts

## 🎓 Learning Path

### Beginner
1. Run basic analysis on sample file
2. Export results to JSON and text
3. Explore extracted strings

### Intermediate
1. Write Python scripts using the API
2. Filter and analyze specific data
3. Compare multiple files

### Advanced
1. Extend the opcode dictionary
2. Implement custom analysis patterns
3. Integrate with other reverse engineering tools
4. Contribute improvements to the project

## 📞 Getting Help

- Check the README: `EX4_DISASSEMBLER_README.md`
- Run help command: `python3 ex4_disassembler.py --help`
- Review examples: `ex4_analyzer_example.py`
- Read the source code: `ex4_disassembler.py`

## ⚡ Performance Tips

### For Large Files
```python
# Analyze without printing
disasm = EX4Disassembler('large_file.ex4')
report = disasm.analyze()  # Don't call print_summary()

# Export directly
disasm.export_to_json('output.json')
```

### For Batch Processing
```python
# Process multiple files efficiently
import glob

for ex4_file in glob.glob('*.ex4'):
    try:
        disasm = EX4Disassembler(ex4_file)
        disasm.analyze()
        disasm.export_to_json(f"{ex4_file}.json")
    except Exception as e:
        print(f"Error with {ex4_file}: {e}")
```

## 🎉 Success!

You're now ready to analyze EX4 files! Start with simple analysis and gradually explore more advanced features.

Happy reverse engineering! 🔍
