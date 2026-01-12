#!/bin/bash
# =============================================================================
# MSCS630 Lab 1 - Run Script
# =============================================================================
# This script runs the multithreaded word frequency counter program
# with the sample text file and a specified number of segments.
#
# Usage: 
#   ./run_program.sh              (uses default 4 segments)
#   ./run_program.sh <num_segments>
#
# Example:
#   ./run_program.sh 3
# =============================================================================

# Default number of segments
NUM_SEGMENTS=${1:-4}

# Input file
INPUT_FILE="sample_text.txt"

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is required but not installed."
    exit 1
fi

# Check if input file exists
if [ ! -f "$INPUT_FILE" ]; then
    echo "Error: Input file '$INPUT_FILE' not found."
    exit 1
fi

# Check if the main program exists
if [ ! -f "word_frequency_counter.py" ]; then
    echo "Error: Program file 'word_frequency_counter.py' not found."
    exit 1
fi

echo "=============================================="
echo "Running Multithreaded Word Frequency Counter"
echo "=============================================="
echo "Input file: $INPUT_FILE"
echo "Number of segments: $NUM_SEGMENTS"
echo "=============================================="
echo ""

# Run the program
python3 word_frequency_counter.py "$INPUT_FILE" "$NUM_SEGMENTS"

echo ""
echo "=============================================="
echo "Script completed."
echo "=============================================="
