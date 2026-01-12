# MSCS630 - Lab 1: Word Frequency Counter Using Multithreading

## Overview

This lab demonstrates multithreading concepts using Python by implementing a word frequency counter that:
1. Reads a text file and partitions it into N segments
2. Processes each segment using a separate thread
3. Computes word frequencies for each segment (intermediate results)
4. Consolidates all results into a final word frequency count

## Files Included

| File | Description |
|------|-------------|
| `word_frequency_counter.py` | Main Python program implementing multithreaded word frequency counting |
| `sample_text.txt` | Sample input text file for testing |
| `run_program.sh` | Shell script to easily run the program |
| `README.md` | This documentation file |

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only Python standard library)

### Installing Python 3.6+

- **Windows**: Download from [python.org/downloads](https://www.python.org/downloads/), run installer, check "Add Python to PATH"
- **macOS**: Run `brew install python3` (requires [Homebrew](https://brew.sh)) or download from [python.org](https://www.python.org/downloads/)
- **Linux**: Run `sudo apt update && sudo apt install python3` (Debian/Ubuntu) or `sudo yum install python3` (RHEL/CentOS)

Verify installation: `python3 --version`

## How to Run

### Method 1: Using the Shell Script

```bash
# Make the script executable (first time only)
chmod +x run_program.sh

# Run with default 4 segments
./run_program.sh

# Run with custom number of segments
./run_program.sh 3
```

### Method 2: Direct Python Execution

```bash
# Basic usage
python3 word_frequency_counter.py <input_file> <num_segments>

# Example with 4 segments
python3 word_frequency_counter.py sample_text.txt 4

# Example with 2 segments
python3 word_frequency_counter.py sample_text.txt 2
```