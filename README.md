# AES Block Cipher Modes

Python implementations of AES-128 encryption/decryption under three block
cipher modes of operation, built directly on the ECB primitive
(`Cryptodome.Cipher.AES.MODE_ECB`) rather than PyCryptodome's built-in
CBC/CFB modes:

| File      | Mode | Description |
|-----------|------|-------------|
| `ecb.py`  | ECB  | Electronic Codebook — each block encrypted independently. |
| `cbc.py`  | CBC  | Cipher Block Chaining — each plaintext block is XORed with the previous ciphertext block before encryption. |
| `cfb.py`  | CFB  | Cipher Feedback — a stream-cipher-style mode built from the block cipher, where the previous ciphertext block is encrypted to form a keystream that's XORed with the plaintext. |

Padding uses PKCS#7-style byte padding (`pad`/`unpad`), and CBC/CFB use a
fixed IV.

## Usage

Each script exposes the same CLI:

```
python3 <mode>.py -e <hex plaintext>       # encrypt hex bytes, print hex ciphertext
python3 <mode>.py -s '<plaintext string>'  # encrypt a string, print hex ciphertext
python3 <mode>.py -d <hex ciphertext>      # decrypt hex bytes
python3 <mode>.py -u <hex ciphertext>      # decrypt and print as a string
```

Example:

```
python3 cbc.py -s 'Congratulations! You have earned the credit!'
python3 cbc.py -u <hex ciphertext from above>
```

## Requirements

- Python 3
- [`pycryptodomex`](https://pypi.org/project/pycryptodomex/) (`pip install pycryptodomex`)

## Note

The AES key (and IV, for CBC/CFB) are hardcoded in each script for
demonstration purposes — do not reuse this code as-is for anything that
needs real key management.
