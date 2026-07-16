#!/usr/bin/env python3
"""
DecodeLabs Industrial Training Kit - Project 2
Frequency Analyzer: Demonstrating Caesar Cipher Vulnerability
Author: Awais-0806
Batch: 2026
"""

from collections import Counter
import string

def analyze_frequency(text: str) -> None:
    """
    Analyzes letter frequency in the given text.
    Shows why Caesar Cipher is vulnerable to frequency analysis.
    """
    # Filter only alphabetic characters (ignore spaces/punctuation)
    letters_only = [char.upper() for char in text if char.isalpha()]
    
    if not letters_only:
        print("No alphabetic characters to analyze!")
        return
    
    total = len(letters_only)
    frequency = Counter(letters_only)
    
    print("\n=== FREQUENCY ANALYSIS (VULNERABILITY DEMO) ===")
    print(f"Total alphabetic characters: {total}")
    print("\nLetter Frequencies:")
    print("-" * 40)
    
    # Sort by frequency (highest first)
    for letter, count in frequency.most_common():
        percentage = (count / total) * 100
        bar = "█" * int(percentage / 2)  # Visual bar chart
        print(f"  {letter}: {count:>3} ({percentage:>5.1f}%) {bar}")
    
    # Identify the most common letter
    most_common_letter, most_common_count = frequency.most_common(1)[0]
    most_common_pct = (most_common_count / total) * 100
    
    print("\n" + "=" * 40)
    print(f"🔍 MOST COMMON LETTER: '{most_common_letter}' ({most_common_pct:.1f}%)")
    
    # In English, 'E' is the most common (~12.7%). If 'E' maps to some letter,
    # we can guess the shift.
    if most_common_pct > 10:
        print("\n⚠️  VULNERABILITY DETECTED!")
        print(f"   The letter '{most_common_letter}' appears {most_common_pct:.1f}% of the time.")
        print("   In English, 'E' appears ~12.7% of the time.")
        print("   This pattern preservation allows attackers to guess the shift key.")
    else:
        print("\nℹ️  Frequency pattern is less distinct (short text or low entropy).")

def main():
    print("\n=== DECODELABS FREQUENCY ANALYZER ===")
    print("This tool demonstrates why Caesar Cipher is vulnerable.\n")
    
    text = input("Enter text to analyze (ciphertext or plaintext): ")
    analyze_frequency(text)

if __name__ == "__main__":
    main()