\# DecodeLabs Industrial Training Kit – Project 2

\## Security Analyst Report: Caesar Cipher Implementation



\*\*Batch:\*\* 2026  

\*\*Author:\*\* Awais-0806  

\*\*Date:\*\* 09/07/2026  

\*\*Project Status:\*\* COMPLETE



\---



\## Executive Summary



This project implements the Caesar Cipher, a classical mono-alphabetic substitution cipher, as part of the DecodeLabs Industrial Training Kit. The implementation successfully demonstrates the core concepts of data confidentiality, including encryption, decryption, and the IPO (Input-Process-Output) model.



The tool is designed as an educational exercise to understand:

\- How mathematical transformations protect data in transit.

\- The importance of key management in symmetric encryption.

\- Why classical ciphers are vulnerable to modern cryptanalysis.



\---



\## Implementation Highlights



\### 1. IPO Cycle

\- \*\*Input:\*\* Plaintext (e.g., `HELLO WORLD`) + Shift Key (e.g., `3`)

\- \*\*Process:\*\* Shift each alphabetic character using `E(x) = (x + n) % 26`

\- \*\*Output:\*\* Ciphertext (e.g., `KHOOR ZRUOG`)



\### 2. Mathematical Foundation

\- `ord()` – Convert character to integer.

\- `chr()` – Convert integer back to character.

\- `% 26` – Wrap around to stay within the alphabet bounds.



\### 3. Edge Case Handling

\- Preserves spaces, numbers, and punctuation.

\- Maintains case (uppercase/lowercase) throughout the transformation.



\### 4. Symmetric Key

\- Same key used for encryption and decryption.

\- Decryption is simply encryption with a negative shift: `D(x) = (x - n) % 26`



\---



\## Vulnerability Assessment



\### 1. Tiny Key Space (CVSS: 5.3 | MEDIUM)

\- \*\*Issue:\*\* Only 25 possible shifts exist.

\- \*\*Impact:\*\* An attacker can brute-force all keys in milliseconds.

\- \*\*Mitigation:\*\* Not applicable — this is a fundamental limitation of the Caesar Cipher.



\### 2. Pattern Preservation (Frequency Analysis)

\- \*\*Issue:\*\* The ciphertext preserves the frequency distribution of the plaintext.

\- \*\*Impact:\*\* Attackers can use statistical analysis to guess the shift key.

\- \*\*Demonstration:\*\* The `frequency\_analyzer.py` script shows the most common letter in ciphertext, allowing attackers to map it to `E` in English.



\---



\## Vulnerability Scoring (CVSS v3.1)



| Vulnerability | CVSS Vector | Score | Severity |

| :--- | :--- | :--- | :--- |

| Tiny Key Space | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N | 5.3 | \*\*MEDIUM\*\* |

| Pattern Preservation | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N | 5.3 | \*\*MEDIUM\*\* |



\---



\## Test Suite Results



| Test Case | Input | Shift | Expected Output | Status |

| :--- | :--- | :--- | :--- | :--- |

| Encrypt (Lowercase) | `hello world` | `3` | `khoor zruog` | ✅ PASS |

| Encrypt (Uppercase) | `HELLO WORLD` | `3` | `KHOOR ZRUOG` | ✅ PASS |

| Decrypt | `KHOOR ZRUOG` | `3` | `HELLO WORLD` | ✅ PASS |

| Edge Case (Spaces) | `HELLO WORLD` | `5` | `MJQQT BTWQI` | ✅ PASS |

| Edge Case (Punctuation) | `HELLO!` | `3` | `KHOOR!` | ✅ PASS |

| Symmetry | `HELLO WORLD` → Encrypt → Decrypt | `3` | `HELLO WORLD` | ✅ PASS |



\---



\## Attack Demonstration: Brute-Force



The `brute\_force\_caesar.py` script successfully cracked the ciphertext:



\*\*Ciphertext:\*\* `AOL XBPJR IYVDU MVE QBTWZ VCLY AOL SHGF KVN`  

\*\*Shift:\*\* `7`  

\*\*Decrypted:\*\* `THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG`



\*\*Short Text Test:\*\*

\*\*Ciphertext:\*\* `khoor zruog`  

\*\*Shift:\*\* `3`  

\*\*Decrypted:\*\* `hello world`



\---



\## Debugging Highlight



The `is\_readable()` function was enhanced to detect English text even in short messages like "hello world" by checking:

\- Vowel ratios (20%-60% = English)

\- Alphabetic ratios (≥ 70% alphabetic)

\- Expanded common word lists (including "HELLO", "WORLD", "TEST", etc.)

\- Short text bonus (if len ≤ 15 and at least 1 common word found)



\---



\## Final Security Analyst Note



> \*"The Caesar Cipher is a lockbox, not a vault. It demonstrates the mechanics of encryption but fails in modern security due to pattern preservation and tiny key space. This is why modern cryptography evolved to AES with confusion, diffusion, and 128-bit keys."\*



\---



\## Deliverable Status



✅ \*\*PROJECT COMPLETE\*\*  

✅ \*\*DOCUMENTATION SUBMITTED\*\*  

✅ \*\*GITHUB REPOSITORY LIVE\*\*



\---



\## Author



\*\*Awais-0806\*\* – Batch 2026  

DecodeLabs Industrial Training Program

