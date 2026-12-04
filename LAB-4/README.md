# CSE-478: Introduction to Computer Security
## Lab 4: Programming Symmetric & Asymmetric Crypto

**Language:** Python 3 | **Environment:** Ubuntu Linux (VMware) | **Libraries:** `cryptography`, `matplotlib`

---

## 1. How to Execute the Program

### Prerequisites & Installation
```bash
mkdir -p keys files screenshots
pip3 install cryptography matplotlib
```

### Running the Interactive CLI Tool
```bash
echo "Hello SUST CSE-478 Lab 4!" > files/sample.txt
python3 crypto_tool.py
```

### Available CLI Menu Options
1. **Generate & Save Keys:** Generates AES-128 (`aes_128.key`), AES-256 (`aes_256.key`), a 128-bit IV (`aes_iv.bin`), and a 2048-bit RSA key pair (`rsa_private.pem`, `rsa_public.pem`) inside `keys/`.
2. **AES Encryption & Decryption:** Supports `128-bit` and `256-bit` keys with `ECB` (PKCS#7 padded) and `CFB` modes. Encrypts an input file to an output binary file and decrypts it back to the console.
3. **RSA Encryption & Decryption:** Encrypts a file using RSA-2048 with OAEP (SHA-256) padding and decrypts it using the private key.
4. **RSA Digital Signature:** Signs a file using RSA-PSS (SHA-256) to produce a `.sig` file, and verifies authenticity using the public key.
5. **SHA-256 Hashing:** Computes and displays the 256-bit SHA-256 digest of any file.
6. **Execution Time Benchmark & Graph Plotting:** Measures execution time across 5 different key sizes starting from $N = 16\text{ bits}$ for both AES and RSA and generates `screenshots/execution_time_graphs.png`.

---

## 2. Execution Time Analysis & Graphs ($N$ bits)

### Benchmark Plot
![Execution Time vs Key Length](screenshots/execution_time_graphs.png)

### Observations & Explanations

| Algorithm | Tested Key Sizes ($N$ bits) | Time Complexity Trend | Key Observations |
| :--- | :--- | :--- | :--- |
| **AES (Symmetric)** | `16, 32, 64, 128, 256` | Nearly flat / Linear ($O(1)$ per block) | Execution time stays almost constant (~0.01–0.02 ms), increasing only slightly from 128-bit (10 rounds) to 256-bit (14 rounds). Symmetric operations rely on fast bitwise XOR and substitution-permutation networks. |
| **RSA (Asymmetric)** | `16, 64, 256, 512, 1024` | Polynomial / Cubic growth ($O(N^3)$) | Execution time increases sharply as $N$ grows. Furthermore, **RSA Decryption is significantly slower than Encryption** because the public exponent ($e = 65537$) is small, whereas the private exponent ($d$) has full bit-length $N$, requiring heavy modular exponentiation ($c^d \bmod n$). |

* **Why $N = 16$ bits requires custom modular arithmetic for RSA:** Standard cryptographic backends (OpenSSL) enforce a minimum RSA modulus of 512 bits for security. To evaluate $N = 16\text{ bits}$ as required by the experiment, textbook modular exponentiation (`pow(m, e, n)`) was implemented for the RSA benchmark curve.

---

## 3. References & Credits (Code Snippets & Documentation)

As required by the lab instructions, the cryptographic implementations in `crypto_tool.py` were adapted from the following official documentation and tutorials:
1. **Python `cryptography` Library — Symmetric Encryption (AES ECB/CFB & PKCS#7 Padding):**
   https://cryptography.io/en/latest/hazmat/primitives/symmetric-encryption/
2. **Python `cryptography` Library — Asymmetric RSA Encryption & PSS Digital Signatures:**
   https://cryptography.io/en/latest/hazmat/primitives/asymmetric/rsa/
3. **Python `cryptography` Library — Cryptographic Hashing (SHA-256):**
   https://cryptography.io/en/latest/hazmat/primitives/cryptographic-hashes/
4. **Python Cryptography Concepts Reference (Lab Manual Provided Resource):**
   https://www.laurentluce.com/posts/python-and-cryptography-with-pycrypto/

---

### Attached Files
* **Source Code:** [`crypto_tool.py`](crypto_tool.py)
* **Generated Keys:** [`aes_128.key`](keys/aes_128.key) | [`aes_256.key`](keys/aes_256.key) | [`aes_iv.bin`](keys/aes_iv.bin) | [`rsa_private.pem`](keys/rsa_private.pem) | [`rsa_public.pem`](keys/rsa_public.pem)
* **Data & Signature Files:** [`sample.txt`](files/sample.txt) | [`aes_enc.bin`](files/aes_enc.bin) | [`rsa_enc.bin`](files/rsa_enc.bin) | [`file.sig`](files/file.sig)
* **Benchmark Graph:** [`execution_time_graphs.png`](screenshots/execution_time_graphs.png)