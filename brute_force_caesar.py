#!/usr/bin/env python3
"""
DecodeLabs Industrial Training Kit - Project 2
Brute-Force Caesar Cipher: Demonstrating "Tiny Key Space" Vulnerability
Author: Awais-0806
Batch: 2026
"""

import string
import re

def decrypt_with_shift(ciphertext: str, shift: int) -> str:
    """
    Decrypts ciphertext using a specific shift key.
    Uses the same logic as the main cipher (negative shift).
    """
    result = []
    for char in ciphertext:
        if 'A' <= char <= 'Z':
            shifted = (ord(char) - ord('A') - shift) % 26
            result.append(chr(shifted + ord('A')))
        elif 'a' <= char <= 'z':
            shifted = (ord(char) - ord('a') - shift) % 26
            result.append(chr(shifted + ord('a')))
        else:
            result.append(char)
    return ''.join(result)

def is_readable(text: str) -> bool:
    """
    IMPROVED HEURISTIC: Checks if text looks like English.
    Works for both short and long texts.
    """
    text_upper = text.upper()
    
    # 1. Common English words (expanded list)
    common_words = [
        'THE', 'AND', 'ING', 'ION', 'TION', 'ENT', 'FOR', 'YOU', 
        'WITH', 'THAT', 'THIS', 'FROM', 'HAVE', 'ARE', 'WAS',
        'HELLO', 'WORLD', 'TEST', 'HELP', 'CODE', 'DATA', 'SECURE',
        'CYBER', 'SECURITY', 'ANALYST', 'PROJECT', 'DECODELABS'
    ]
    
    word_count = 0
    for word in common_words:
        if word in text_upper:
            word_count += 1
    
    # 2. Check if most characters are alphabetic (not symbols/numbers)
    alpha_count = sum(1 for char in text if char.isalpha())
    alpha_ratio = alpha_count / len(text) if len(text) > 0 else 0
    
    # 3. Check for common English letter patterns (vowels + consonants)
    vowels = 'AEIOU'
    vowel_count = sum(1 for char in text_upper if char in vowels)
    vowel_ratio = vowel_count / alpha_count if alpha_count > 0 else 0
    
    # 4. Scoring logic
    score = 0
    
    # If at least 1 common word found
    if word_count >= 1:
        score += 2
    
    # If at least 2 common words found (for longer texts)
    if word_count >= 2:
        score += 2
    
    # If text is mostly alphabetic (≥ 70%)
    if alpha_ratio >= 0.7:
        score += 1
    
    # If vowel ratio is between 20% and 60% (typical for English)
    if 0.2 <= vowel_ratio <= 0.6:
        score += 1
    
    # For very short texts (like "hello world"), we need lower threshold
    if len(text) <= 15 and word_count >= 1:
        score += 2  # Bonus for short texts with common words
    
    # Return True if score is high enough
    return score >= 3

def brute_force(ciphertext: str) -> None:
    """
    Try all 25 possible shifts and display results.
    Highlights the "Tiny Key Space" vulnerability.
    """
    print("\n" + "=" * 60)
    print("🔓 BRUTE-FORCE ATTACK (TINY KEY SPACE DEMO)")
    print("=" * 60)
    print(f"Ciphertext: {ciphertext}\n")
    print("Trying all 25 possible shifts...\n")
    print("-" * 60)
    
    found_candidates = []
    
    for shift in range(1, 26):
        decrypted = decrypt_with_shift(ciphertext, shift)
        readable = is_readable(decrypted)
        
        # Mark with ★ if it looks like English
        marker = "★" if readable else " "
        display_text = decrypted[:50] + ('...' if len(decrypted) > 50 else '')
        print(f"Shift {shift:>2}: {marker} {display_text}")
        
        if readable:
            found_candidates.append((shift, decrypted))
    
    print("-" * 60)
    
    if found_candidates:
        print("\n✅ POTENTIAL READABLE TEXT FOUND!")
        print("The following shifts produced text with common English patterns:\n")
        for shift, text in found_candidates:
            print(f"  ✅ Shift {shift}: {text}")
        print("\n⚠️  VULNERABILITY CONFIRMED!")
        print("  - Only 25 keys to try (instant brute-force)")
        print("  - Automated detection using English language patterns")
        print("  - This is why Caesar Cipher is NOT secure for modern encryption")
    else:
        print("\n❌ No clear English text found.")
        print("   Possible reasons:")
        print("   - Text is too short (try encrypting a longer message)")
        print("   - Text is not in English")
        print("   - Ciphertext contains too many non-alphabetic characters")

def main():
    print("\n=== DECODELABS BRUTE-FORCE ATTACK TOOL ===")
    print("Demonstrating the 'Tiny Key Space' vulnerability.\n")
    
    ciphertext = input("Enter ciphertext to crack: ")
    brute_force(ciphertext)

if __name__ == "__main__":
    main()