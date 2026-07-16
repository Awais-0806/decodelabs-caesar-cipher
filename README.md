\# DecodeLabs Industrial Training Kit – Project 2

\## Basic Encryption \& Decryption (Caesar Cipher)



\*\*Batch:\*\* 2026  

\*\*Author:\*\* Awais-0806  

\*\*Status:\*\* ✅ COMPLETE \& SUBMITTED



\---



\## Overview



This project implements the \*\*Caesar Cipher\*\* — a classical mono-alphabetic substitution cipher. The tool encrypts plaintext by shifting each alphabetic character by a user-defined key (shift) and decrypts it by reversing the shift.



The implementation follows the \*\*IPO Model\*\* (Input → Process → Output) and demonstrates:

\- Mathematical transformation using `ord()`, `chr()`, and modulo arithmetic (`% 26`).

\- Symmetric encryption (same key for encryption and decryption).

\- \*\*Vulnerability awareness\*\*: Pattern preservation (frequency analysis) and tiny key space (only 25 shifts).



\---



\## Features



\- ✅ Encrypt any text using Caesar Cipher

\- ✅ Decrypt ciphertext back to plaintext

\- ✅ Preserves spaces, numbers, and punctuation

\- ✅ Case-sensitive (uppercase/lowercase preserved)

\- ✅ Automatic test suite to validate encryption/decryption cycle

\- ✅ \*\*Frequency Analyzer\*\* to demonstrate pattern preservation vulnerability

\- ✅ \*\*Brute-Force Attack Tool\*\* to crack ciphertext (demonstrates tiny key space)



\---



\## Requirements



\- Python 3.6 or higher

\- No external libraries required



\---



\## Installation \& Setup



```bash

git clone https://github.com/Awais-0806/decodelabs-caesar-cipher.git

cd decodelabs-caesar-cipher

