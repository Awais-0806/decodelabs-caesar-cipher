#!/usr/bin/env python3
"""
DecodeLabs Industrial Training Kit - Project 2
Caesar Cipher: Basic Encryption & Decryption
Author: Awais-0806
Batch: 2026
"""

import sys

def encrypt(plaintext: str, shift: int) -> str:
    """
    Encrypts plaintext using Caesar Cipher.
    Shifts alphabetic characters by 'shift' positions.
    Preserves case (Upper/Lower) and leaves non-alphabets unchanged.
    """
    result = []
    for char in plaintext:
        if 'A' <= char <= 'Z':
            # Shift uppercase, wrap using modulo 26
            shifted = (ord(char) - ord('A') + shift) % 26
            result.append(chr(shifted + ord('A')))
        elif 'a' <= char <= 'z':
            # Shift lowercase, wrap using modulo 26
            shifted = (ord(char) - ord('a') + shift) % 26
            result.append(chr(shifted + ord('a')))
        else:
            # Pass-through for spaces, numbers, and punctuation
            result.append(char)
    return ''.join(result)

def decrypt(ciphertext: str, shift: int) -> str:
    """
    Decrypts ciphertext using Caesar Cipher.
    Since it's symmetric, decryption is just encryption with a negative shift.
    """
    return encrypt(ciphertext, -shift)

def run_test_suite():
    """Test harness to validate the logic based on DecodeLabs requirements."""
    test_shift = 3
    plaintext = "HELLO WORLD"
    expected_cipher = "KHOOR ZRUOG"
    
    cipher = encrypt(plaintext, test_shift)
    decrypted = decrypt(cipher, test_shift)
    
    print("\n=== DECODELABS PROJECT 2 TEST SUITE ===")
    print(f"Original   : {plaintext}")
    print(f"Shift      : {test_shift}")
    print(f"Encrypted  : {cipher}")
    print(f"Decrypted  : {decrypted}")
    
    if cipher == expected_cipher and decrypted == plaintext:
        print("\n✅ TEST PASSED: Encrypt/Decrypt cycle is perfectly symmetrical.")
        return True
    else:
        print("\n❌ TEST FAILED: Check your logic.")
        return False

def main():
    """Interactive CLI for Caesar Cipher."""
    print("\n=== DECODELABS CAESAR CIPHER (PROJECT 2) ===")
    
    # Basic test run automatically first
    run_test_suite()
    
    while True:
        print("\n--- MAIN MENU ---")
        print("1. Encrypt Text")
        print("2. Decrypt Text")
        print("3. Exit")
        choice = input("Select option (1/2/3): ").strip()
        
        if choice == '3':
            print("Exiting Cipher Tool. Stay secure!")
            break
        
        if choice not in ('1', '2'):
            print("Invalid choice. Please select 1, 2, or 3.")
            continue
        
        text = input("Enter the text: ")
        
        # Input validation for shift key
        try:
            shift = int(input("Enter shift key (Integer): "))
        except ValueError:
            print("Invalid shift! Please enter an integer.")
            continue
        
        if choice == '1':
            output = encrypt(text, shift)
            print(f"\n🔒 ENCRYPTED TEXT: {output}")
        else:
            output = decrypt(text, shift)
            print(f"\n🔓 DECRYPTED TEXT: {output}")

if __name__ == "__main__":
    main()