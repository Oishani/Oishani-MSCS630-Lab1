#!/usr/bin/env python3
"""
Usage:
    python word_frequency_counter.py <input_file> <num_segments>
    
Example:
    python word_frequency_counter.py sample_text.txt 4
"""

import threading
import sys
import re
from collections import Counter
from typing import List, Dict


class WordFrequencyThread(threading.Thread):
    """
    A thread class that processes a segment of text and computes word frequencies.
    
    Each thread:
    - Receives a segment of text to process
    - Computes word frequency for that segment
    - Stores the result in an intermediate data structure
    """
    
    def __init__(self, thread_id: int, segment: str, results: Dict[int, Counter], lock: threading.Lock):
        """
        Initialize the word frequency thread.
        
        Args:
            thread_id: Unique identifier for this thread
            segment: The text segment this thread will process
            results: Shared dictionary to store intermediate results
            lock: Threading lock for safe access to shared resources
        """
        super().__init__()
        self.thread_id = thread_id
        self.segment = segment
        self.results = results
        self.lock = lock
        self.word_count = Counter()  # Local word count for this thread
    
    def run(self):
        """
        Main execution method for the thread.
        Processes the assigned text segment and computes word frequencies.
        """
        print(f"\n[Thread {self.thread_id}] Starting processing...")
        
        # Clean and tokenize the text segment
        # Convert to lowercase and extract only alphabetic words
        words = self.extract_words(self.segment)
        
        # Count word frequencies for this segment
        self.word_count = Counter(words)
        
        # Use lock to safely store results in the shared dictionary
        with self.lock:
            self.results[self.thread_id] = self.word_count
        
        print(f"[Thread {self.thread_id}] Completed processing. Found {len(self.word_count)} unique words.")
    
    def extract_words(self, text: str) -> List[str]:
        """
        Extract and clean words from the text.
        
        Args:
            text: Raw text to process
            
        Returns:
            List of cleaned, lowercase words
        """
        # Use regex to find all words (alphabetic characters only)
        # Convert to lowercase for consistent counting
        words = re.findall(r'[a-zA-Z]+', text.lower())
        return words


def read_file(filepath: str) -> str:
    """
    Read the entire contents of a text file.
    
    Args:
        filepath: Path to the input text file
        
    Returns:
        The complete text content of the file
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.")
        sys.exit(1)
    except IOError as e:
        print(f"Error reading file: {e}")
        sys.exit(1)


def partition_text(text: str, num_segments: int) -> List[str]:
    """
    Partition the text into N approximately equal segments.
    
    The partitioning is done by character count to ensure roughly equal
    workload distribution among threads. We try to split at word boundaries
    to avoid cutting words in half.
    
    Args:
        text: The complete text to partition
        num_segments: Number of segments to create
        
    Returns:
        List of text segments
    """
    if num_segments <= 0:
        raise ValueError("Number of segments must be positive")
    
    if num_segments == 1:
        return [text]
    
    # Calculate approximate segment size
    total_length = len(text)
    segment_size = total_length // num_segments
    
    segments = []
    start = 0
    
    for i in range(num_segments - 1):
        # Find the end position for this segment
        end = start + segment_size
        
        # Adjust to avoid splitting words - find the next space or end of text
        while end < total_length and text[end] not in ' \n\t':
            end += 1
        
        segments.append(text[start:end])
        start = end
    
    # Add the last segment (includes any remaining text)
    segments.append(text[start:])
    
    return segments


def print_intermediate_results(results: Dict[int, Counter]):
    """
    Display the intermediate word frequency results from each thread.
    
    Args:
        results: Dictionary mapping thread IDs to their word frequency counts
    """
    print("\n" + "=" * 70)
    print("INTERMEDIATE RESULTS (Word Frequencies per Thread)")
    print("=" * 70)
    
    for thread_id in sorted(results.keys()):
        word_count = results[thread_id]
        print(f"\n--- Thread {thread_id} Results ---")
        print(f"Total unique words: {len(word_count)}")
        print(f"Total word count: {sum(word_count.values())}")
        print("Word frequencies (sorted by frequency):")
        
        # Sort by frequency (descending) and display
        sorted_words = word_count.most_common()
        for word, count in sorted_words:
            print(f"  '{word}': {count}")


def consolidate_results(results: Dict[int, Counter]) -> Counter:
    """
    Consolidate word frequencies from all threads into a final count.
    
    Args:
        results: Dictionary mapping thread IDs to their word frequency counts
        
    Returns:
        Consolidated Counter with total word frequencies
    """
    final_count = Counter()
    
    # Merge all intermediate results
    for thread_id, word_count in results.items():
        final_count.update(word_count)
    
    return final_count


def print_final_results(final_count: Counter):
    """
    Display the final consolidated word frequency results.
    
    Args:
        final_count: Counter containing the final word frequencies
    """
    print("\n" + "=" * 70)
    print("FINAL CONSOLIDATED WORD FREQUENCY COUNT")
    print("=" * 70)
    print(f"\nTotal unique words: {len(final_count)}")
    print(f"Total word count: {sum(final_count.values())}")
    print("\nFinal word frequencies (sorted by frequency, descending):")
    print("-" * 40)
    
    # Sort by frequency (descending) and display
    sorted_words = final_count.most_common()
    for word, count in sorted_words:
        print(f"  '{word}': {count}")


def main():
    """
    Main function that orchestrates the multithreaded word frequency counting.
    
    Steps:
    1. Parse command-line arguments
    2. Read the input file
    3. Partition the text into N segments
    4. Create and start N threads (one per segment)
    5. Wait for all threads to complete
    6. Display intermediate results
    7. Consolidate and display final results
    """
    # Parse command-line arguments
    if len(sys.argv) != 3:
        print("Usage: python word_frequency_counter.py <input_file> <num_segments>")
        print("Example: python word_frequency_counter.py sample_text.txt 4")
        sys.exit(1)
    
    input_file = sys.argv[1]
    
    try:
        num_segments = int(sys.argv[2])
        if num_segments <= 0:
            raise ValueError("Number of segments must be positive")
    except ValueError as e:
        print(f"Error: Invalid number of segments. {e}")
        sys.exit(1)
    
    print("=" * 70)
    print("MULTITHREADED WORD FREQUENCY COUNTER")
    print("=" * 70)
    print(f"Input file: {input_file}")
    print(f"Number of segments/threads: {num_segments}")
    
    # Step 1: Read the input file
    print("\n[Main] Reading input file...")
    text = read_file(input_file)
    print(f"[Main] File read successfully. Total characters: {len(text)}")
    
    # Step 2: Partition the text into N segments
    print(f"\n[Main] Partitioning text into {num_segments} segments...")
    segments = partition_text(text, num_segments)
    
    for i, segment in enumerate(segments):
        print(f"[Main] Segment {i}: {len(segment)} characters")
    
    # Step 3: Create shared data structures
    # Dictionary to store intermediate results from each thread
    intermediate_results: Dict[int, Counter] = {}
    # Lock for thread-safe access to shared resources
    lock = threading.Lock()
    
    # Step 4: Create and start threads
    print("\n[Main] Creating and starting threads...")
    threads = []
    
    for i in range(num_segments):
        thread = WordFrequencyThread(
            thread_id=i,
            segment=segments[i],
            results=intermediate_results,
            lock=lock
        )
        threads.append(thread)
        thread.start()  # Start the thread
    
    # Step 5: Wait for all threads to complete (join)
    print("\n[Main] Waiting for all threads to complete...")
    for thread in threads:
        thread.join()  # Block until thread completes
    
    print("\n[Main] All threads have completed!")
    
    # Step 6: Display intermediate results from each thread
    print_intermediate_results(intermediate_results)
    
    # Step 7: Consolidate results from all threads
    print("\n[Main] Consolidating results from all threads...")
    final_count = consolidate_results(intermediate_results)
    
    # Step 8: Display final consolidated results
    print_final_results(final_count)
    
    print("\n" + "=" * 70)
    print("Program completed successfully!")
    print("=" * 70)


if __name__ == "__main__":
    main()
