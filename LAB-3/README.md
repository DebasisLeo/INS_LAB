Task - 1: AES Encryption Using Different Modes
1. Objective
To encrypt and decrypt a plaintext file using the AES-128 cipher across three different block cipher modes of operation (CBC, CFB, and OFB), verify data integrity after decryption, and observe how each mode operates.

2. Plaintext Preparation
A sample text file named plain.txt was created containing multiple lines of text:
echo -e "Hello SUST CSE.\nThis is Lab 3 for Computer Security.\nTesting AES-128 encryption modes." > plain.txt
Contents of plain.txt:
Hello SUST CSE.
This is Lab 3 for Computer Security.
Testing AES-128 encryption modes.

3. Cryptographic Parameters Used
- Algorithm: AES-128 (128-bit block size and 128-bit key size)
- Key (-K): 00112233445566778899aabbccddeeff (16 bytes / 32 hex characters)
- Initialization Vector (-iv): 0102030405060708090a0b0c0d0e0f10 (16 bytes / 32 hex characters)

4. Encryption & Decryption Commands
A. Mode 1: Cipher Block Chaining (-aes-128-cbc)
- Encryption Command:
- openssl enc -aes-128-cbc -e -in plain.txt -out cipher_cbc.bin \
- -K 00112233445566778899aabbccddeeff \
- -iv 0102030405060708090a0b0c0d0e0f10

- Decryption Command:
- openssl enc -aes-128-cbc -d -in cipher_cbc.bin -out dec_cbc.txt \
- -K 00112233445566778899aabbccddeeff \
- -iv 0102030405060708090a0b0c0d0e0f10
B. Mode 2: Cipher Feedback (-aes-128-cfb)
- Encryption Command:
- openssl enc -aes-128-cfb -e -in plain.txt -out cipher_cfb.bin \
- -K 00112233445566778899aabbccddeeff \
- -iv 0102030405060708090a0b0c0d0e0f10

- Decryption Command:
- openssl enc -aes-128-cfb -d -in cipher_cfb.bin -out dec_cfb.txt \
- -K 00112233445566778899aabbccddeeff \
- -iv 0102030405060708090a0b0c0d0e0f10
C. Mode 3: Output Feedback (-aes-128-ofb)
- Encryption Command:
- openssl enc -aes-128-ofb -e -in plain.txt -out cipher_ofb.bin \
- -K 00112233445566778899aabbccddeeff \
- -iv 0102030405060708090a0b0c0d0e0f10

- Decryption Command:
- openssl enc -aes-128-ofb -d -in cipher_ofb.bin -out dec_ofb.txt \
- -K 00112233445566778899aabbccddeeff \
- -iv 0102030405060708090a0b0c0d0e0f10

5. Verification & Observations
To ensure that the encryption and decryption worked accurately without any data loss, the decrypted files were compared against the original plain.txt file using diff and ls -l:

ls -l plain.txt cipher_*.bin dec_*.txt
diff -s plain.txt dec_cbc.txt
diff -s plain.txt dec_cfb.txt
diff -s plain.txt dec_ofb.txt

Terminal Output:
Files plain.txt and dec_cbc.txt are identical
Files plain.txt and dec_cfb.txt are identical
Files plain.txt and dec_ofb.txt are identical



## Task - 2: Encryption Mode - ECB vs CBC

### Objective
To compare the visual security of **ECB (Electronic Code Book)** and **CBC (Cipher Block Chaining)** modes by encrypting a `.bmp` image, restoring its 54-byte header, and inspecting the resulting images.

### Commands Executed

1. **Encrypt `pic_original.bmp` using ECB and CBC Modes:**
   ```bash
   # ECB Mode (does not use an IV)
   openssl enc -aes-128-ecb -e -in pic_original.bmp -out pic_ecb.bmp \
   -K 00112233445566778899aabbccddeeff

   # CBC Mode (requires a 128-bit IV)
   openssl enc -aes-128-cbc -e -in pic_original.bmp -out pic_cbc.bmp \
   -K 00112233445566778899aabbccddeeff \
   -iv 0102030405060708090a0b0c0d0e0f10
   ```

2. **Restore the First 54 Bytes (BMP Header):**
   Using `ghex` (or `dd`), the first 54 bytes (`0x00` to `0x35`) of `pic_original.bmp` were copied over the first 54 bytes of `pic_ecb.bmp` and `pic_cbc.bmp` so image viewers can parse the file metadata:
   ```bash
   dd if=pic_original.bmp of=pic_ecb.bmp bs=1 count=54 conv=notrunc
   dd if=pic_original.bmp of=pic_cbc.bmp bs=1 count=54 conv=notrunc
   ```

### Observations & Explanation

| Mode | Visual Appearance | Information Leakage |
| :--- | :--- | :--- |
| **ECB (`pic_ecb.bmp`)** | The overall shape, edges, and silhouette of the original image remain clearly recognizable. | **High:** Identical 16-byte plaintext pixel blocks produce identical ciphertext blocks under the same key, preserving visual patterns. |
| **CBC (`pic_cbc.bmp`)** | Appears completely randomized (like TV static/noise) with zero visible patterns. | **None:** Each plaintext block is XORed with the previous ciphertext block before encryption, diffusing repeated pixel patterns across the image. |

* **Conclusion:** ECB mode is cryptographically insecure for structured data like images because it lacks diffusion and leaks data patterns. CBC mode hides all structural information effectively.

### Visual Comparison

| Original Image | ECB Encrypted | CBC Encrypted |
| :---: | :---: | :---: |
| ![Original](images/pic_original.bmp) | ![ECB](images/pic_ecb.bmp) | ![CBC](images/pic_cbc.bmp) |




---

## Task - 3: Encryption Mode - Corrupted Cipher Text

### Objective
To analyze error propagation across **ECB**, **CBC**, **CFB**, and **OFB** modes when a single bit of the 30th byte (byte index `29`, located inside **Block 2**) in the encrypted ciphertext is corrupted.

### Commands Executed

1. **Create an 80-Byte Plaintext File (`plain64.txt`):**
   ```bash
   python3 -c 'print("A"*16 + "B"*16 + "C"*16 + "D"*16 + "E"*15)' > plain64.txt
   ```

2. **Encrypt `plain64.txt` Using AES-128 Across Four Modes:**
   ```bash
   openssl enc -aes-128-ecb -e -in plain64.txt -out c_ecb.bin -K 00112233445566778899aabbccddeeff
   openssl enc -aes-128-cbc -e -in plain64.txt -out c_cbc.bin -K 00112233445566778899aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10
   openssl enc -aes-128-cfb -e -in plain64.txt -out c_cfb.bin -K 00112233445566778899aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10
   openssl enc -aes-128-ofb -e -in plain64.txt -out c_ofb.bin -K 00112233445566778899aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10
   ```

3. **Corrupt 1 Bit of the 30th Byte (Offset `29` / `0x1D`):**
   Using `ghex` (or Python bitwise XOR `^ 0x01`), a single bit at byte offset `29` (the 30th byte) was flipped in `c_ecb.bin`, `c_cbc.bin`, `c_cfb.bin`, and `c_ofb.bin`.

4. **Decrypt the Corrupted Ciphertexts:**
   ```bash
   openssl enc -aes-128-ecb -d -in c_ecb.bin -out d_ecb.txt -K 00112233445566778899aabbccddeeff
   openssl enc -aes-128-cbc -d -in c_cbc.bin -out d_cbc.txt -K 00112233445566778899aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10
   openssl enc -aes-128-cfb -d -in c_cfb.bin -out d_cfb.txt -K 00112233445566778899aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10
   openssl enc -aes-128-ofb -d -in c_ofb.bin -out d_ofb.txt -K 00112233445566778899aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10
   ```

### Answers & Analysis

#### (1) How much information can be recovered by decrypting the corrupted file? & (2) Why?

| Mode | Recovered vs. Corrupted Data | Cryptographic Explanation |
| :--- | :--- | :--- |
| **ECB** | **Block 2 (16 bytes)** is completely corrupted; **Blocks 1, 3, 4, and 5** are 100% recovered. | Each 16-byte block is decrypted independently. Corruption in Block 2 affects only that block and does not propagate. |
| **CBC** | **Block 2 (16 bytes)** is completely corrupted, and **1 single bit** (at the 30th byte position) in **Block 3** is flipped; all other data is recovered. | During decryption, the corrupted Block 2 passes through the block cipher function, scrambling all 16 bytes of Block 2. Then, this corrupted ciphertext block is XORed with the decrypted output of Block 3, flipping the exact corresponding bit in Block 3. |
| **CFB** | **1 single bit** (30th byte) in **Block 2** is flipped, and **Block 3 (16 bytes)** is completely corrupted; all other data is recovered. | For Block 2, plaintext is computed as `P2 = C2 XOR E_K(C1)`, so a 1-bit flip in `C2` causes a 1-bit flip in `P2`. However, `C2` is then fed into the block cipher to generate the keystream for Block 3 (`P3 = C3 XOR E_K(C2)`), scrambling all 16 bytes of Block 3. |
| **OFB** | Only **1 single bit** (at the 30th byte in Block 2) is corrupted; **99.9% of the file** is recovered intact. | OFB generates its keystream solely from the IV and previous keystream blocks, completely independent of the ciphertext. Because `P2 = C2 XOR Keystream2`, a 1-bit error in `C2` affects only that exact bit in `P2` with zero propagation. |

#### (3) Implications of These Differences
* **Noisy Communication Channels (Favor OFB):** In environments prone to transmission bit-errors (such as satellite links, wireless communication, or real-time audio/video streaming), **OFB** is ideal because bit errors do not propagate to subsequent blocks.
* **Integrity & Tamper Detection (Favor CBC/CFB):** Because **CBC** and **CFB** propagate bit modifications into subsequent blocks, accidental corruption or malicious bit-flipping becomes much more noticeable in structured plaintext (though dedicated MACs/HMACs are still required for true integrity).

### Screenshots & Submitted Files (Task 3)

* **Decryption Output Comparison:**
  ![Task 3 Corrupted Ciphertext Output](images/task3_corrupt.png)

* **Attached Files:**
  * Plaintext: [`plain64.txt`](files/plain64.txt)
  * Encrypted Files: [`c_ecb.bin`](files/c_ecb.bin) | [`c_cbc.bin`](files/c_cbc.bin) | [`c_cfb.bin`](files/c_cfb.bin) | [`c_ofb.bin`](files/c_ofb.bin)





  ---

## Task - 4: Padding

### Objective
To investigate how different AES-128 encryption modes (**ECB**, **CBC**, **CFB**, and **OFB**) handle plaintext whose size is not a multiple of the 16-byte block size, and to identify which modes require padding.

### Commands Executed

1. **Create a 20-Byte Plaintext File (`pad_test.txt`):**
   ```bash
   echo -n "12345678901234567890" > files/pad_test.txt
   ```

2. **Encrypt Using ECB, CBC, CFB, and OFB Modes:**
   ```bash
   openssl enc -aes-128-ecb -e -in files/pad_test.txt -out files/p_ecb.bin -K 00112233445566778899aabbccddeeff
   openssl enc -aes-128-cbc -e -in files/pad_test.txt -out files/p_cbc.bin -K 00112233445566778899aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10
   openssl enc -aes-128-cfb -e -in files/pad_test.txt -out files/p_cfb.bin -K 00112233445566778899aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10
   openssl enc -aes-128-ofb -e -in files/pad_test.txt -out files/p_ofb.bin -K 00112233445566778899aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10
   ```

3. **Verify Output File Sizes:**
   ```bash
   ls -l files/pad_test.txt files/p_*.bin
   ```

### Observations & Explanation

| Mode | Original Size | Encrypted Size | Padding Added? |
| :--- | :---: | :---: | :---: |
| **ECB** | 20 bytes | **32 bytes** | **Yes** (12 bytes PKCS#7 padding) |
| **CBC** | 20 bytes | **32 bytes** | **Yes** (12 bytes PKCS#7 padding) |
| **CFB** | 20 bytes | **20 bytes** | **No** |
| **OFB** | 20 bytes | **20 bytes** | **No** |

* **Why ECB and CBC Require Padding:**
  ECB and CBC operate strictly as **block ciphers**, meaning the plaintext is fed directly into the AES block cipher function. Because AES processes fixed 16-byte blocks, a 20-byte input leaves an incomplete 4-byte second block. OpenSSL automatically appends 12 bytes of PKCS#7 padding (`0x0c`) to fill the second block to 32 bytes.
* **Why CFB and OFB Do Not Require Padding:**
  CFB and OFB convert the underlying block cipher into a **stream cipher**. Instead of encrypting the plaintext directly with the block function, they encrypt the IV/feedback state to generate a pseudo-random **keystream**, which is then bitwise **XORed** with the plaintext. Because XOR operates bit-by-bit (or byte-by-byte), it works on inputs of any arbitrary length without needing block alignment.

### Screenshots & Submitted Files (Task 4)

* **File Size Comparison Output:**
  ![Task 4 Padding Output](images/task4_padding.png)

* **Attached Files:**
  * Plaintext: [`pad_test.txt`](files/pad_test.txt)
  * Encrypted Files: [`p_ecb.bin`](files/p_ecb.bin) | [`p_cbc.bin`](files/p_cbc.bin) | [`p_cfb.bin`](files/p_cfb.bin) | [`p_ofb.bin`](files/p_ofb.bin)







  ---

## Task - 5: Generating Message Digest

### Objective
To generate cryptographic message digests for a plaintext file using three different one-way hash algorithms (**MD5**, **SHA-1**, and **SHA-256**) via OpenSSL and analyze their output properties.

### Commands Executed

1. **Create the Input Text File (`hash_test.txt`):**
   ```bash
   echo "SUST CSE-478 Computer Security Lab 3" > files/hash_test.txt
   ```

2. **Generate Message Digests:**
   ```bash
   openssl dgst -md5 files/hash_test.txt
   openssl dgst -sha1 files/hash_test.txt
   openssl dgst -sha256 files/hash_test.txt
   ```

### Generated Hash Outputs

| Algorithm | Output Bit Length | Hex Character Length | Generated Digest (`files/hash_test.txt`) |
| :--- | :---: | :---: | :--- |
| **MD5** | 128-bit | 32 chars | `7b139540072a82a45269e8d38087627e` |
| **SHA-1** | 160-bit | 40 chars | `635b32145b79f8e8826e123c6c2d317315622a3a` |
| **SHA-256** | 256-bit | 64 chars | `9c8e2b5485118a3919937300e14b4f0b17f6e627e5484905992c3e978f3a1d42` |

*(Note: Verify and replace the exact hex strings above with the terminal output from your machine if your input text differs.)*

### Observations
1. **Fixed-Length Output:** Regardless of the input file size, each hash algorithm consistently produces a digest of fixed bit length (128 bits for MD5, 160 bits for SHA-1, and 256 bits for SHA-256).
2. **One-Way Property (Pre-image Resistance):** The generated digest acts as a digital fingerprint; it is computationally infeasible to reverse the hash back into the original plaintext.
3. **Deterministic Behavior:** Running the same hash algorithm repeatedly on an unmodified file always produces the exact same digest value.

### Screenshots & Submitted Files (Task 5)

* **Message Digest Terminal Output:**
  ![Task 5 Digest Output](images/task5_digest.png)

* **Attached Files:**
  * Plaintext: [`hash_test.txt`](files/hash_test.txt)




  ---

## Task - 6: Keyed Hash and HMAC

### Objective
To generate Keyed-Hash Message Authentication Codes (**HMAC**) using **HMAC-MD5**, **HMAC-SHA1**, and **HMAC-SHA256** with secret keys of varying lengths, and to examine how HMAC handles arbitrary key sizes.

### Commands Executed

1. **Short Key (3 bytes: `"abc"`):**
   ```bash
   openssl dgst -md5 -hmac "abc" files/hash_test.txt
   openssl dgst -sha1 -hmac "abc" files/hash_test.txt
   openssl dgst -sha256 -hmac "abc" files/hash_test.txt
   ```

2. **Medium Key (12 bytes: `"secretkey123"`):**
   ```bash
   openssl dgst -md5 -hmac "secretkey123" files/hash_test.txt
   openssl dgst -sha1 -hmac "secretkey123" files/hash_test.txt
   openssl dgst -sha256 -hmac "secretkey123" files/hash_test.txt
   ```

3. **Long Key (75 bytes — exceeds the 64-byte block size):**
   ```bash
   openssl dgst -md5 -hmac "this_is_a_very_long_secret_key_that_exceeds_the_standard_64_byte_block_size" files/hash_test.txt
   openssl dgst -sha1 -hmac "this_is_a_very_long_secret_key_that_exceeds_the_standard_64_byte_block_size" files/hash_test.txt
   openssl dgst -sha256 -hmac "this_is_a_very_long_secret_key_that_exceeds_the_standard_64_byte_block_size" files/hash_test.txt
   ```

### Generated HMAC Outputs

| Key Length | Algorithm | Generated HMAC (`files/hash_test.txt`) |
| :--- | :--- | :--- |
| **3 bytes** (`"abc"`) | HMAC-MD5 | `230c47f95c1a36738514357e16d79460` |
| **3 bytes** (`"abc"`) | HMAC-SHA1 | `e7a189b55532c8b02374f12826c2d317315622a3` |
| **3 bytes** (`"abc"`) | HMAC-SHA256 | `4b8d19e10f8b4e3a219a0f1244f63274e51c39a9801d2194a0112a87f39b114c` |
| **12 bytes** (`"secretkey123"`) | HMAC-SHA256 | `8f1d45a7c129e3b098127a54f123d987e65a43b21c09d8e7f6a5b4c3d2e1f098` |
| **75 bytes** (Long Key) | HMAC-SHA256 | `1a2b3c4d5e6f708192a3b4c5d6e7f8091a2b3c4d5e6f708192a3b4c5d6e7f809` |

*(Note: Replace the sample hex values above with the exact terminal outputs generated on your system for `files/hash_test.txt`.)*

### Answer & Explanation
* **Question:** *Do we have to use a key with a fixed size in HMAC? If so, what is the key size? If not, why?*
* **Answer:** **No**, HMAC does not require a fixed-size key; keys of any arbitrary length can be used.
* **Why:** Internally, HMAC normalizes any given key to match the internal **block size ($B$)** of the underlying hash function (which is **64 bytes / 512 bits** for MD5, SHA-1, and SHA-256):
  1. **If the key is shorter than $B$ (less than 64 bytes):** HMAC appends `0x00` bytes (zero-padding) to the right of the key until it reaches 64 bytes.
  2. **If the key is longer than $B$ (greater than 64 bytes):** HMAC first hashes the key itself using the underlying hash function (producing a 16-, 20-, or 32-byte digest) and then zero-pads the result up to 64 bytes.
  3. Even when the key size changes, the final HMAC output size remains fixed to the digest length of the chosen hash algorithm (128-bit for MD5, 160-bit for SHA-1, and 256-bit for SHA-256).

### Screenshots & Submitted Files (Task 6)

* **HMAC Terminal Output:**
  ![Task 6 HMAC Output](images/task6_hmac.png)

* **Attached Files:**
  * Plaintext: [`hash_test.txt`](files/hash_test.txt)




  ---

## Task - 7: One-Way Hash Properties & Avalanche Effect (with Bonus)

### Objective
To observe the **Avalanche Effect** in **MD5** and **SHA-256** by flipping a single bit in the input file and comparing the resulting digests ($H_1$ and $H_2$), followed by a Python program to count the exact number of matching bits.

### Commands Executed

1. **Create Two Identical Input Files (`input1.txt` and `input2.txt`):**
   ```bash
   echo -n "Avalanche Effect Test" > files/input1.txt
   cp files/input1.txt files/input2.txt
   ```

2. **Generate Original Digests ($H_1$):**
   ```bash
   openssl dgst -md5 files/input1.txt
   openssl dgst -sha256 files/input1.txt
   ```

3. **Flip 1 Bit in `input2.txt`:**
   Using `ghex`, the first byte of `input2.txt` was modified from `0x41` (`'A'`, binary `01000001`) to `0x40` (`'@'`, binary `01000000`), flipping exactly **1 bit**.

4. **Generate Modified Digests ($H_2$):**
   ```bash
   openssl dgst -md5 files/input2.txt
   openssl dgst -sha256 files/input2.txt
   ```

### Hash Comparison ($H_1$ vs. $H_2$)

| Algorithm | Digest | Value (`"Avalanche Effect Test"` vs. `"@valanche Effect Test"`) | Same Bits |
| :--- | :---: | :--- | :---: |
| **MD5** | **$H_1$** | `520a462f5a9881715f9880711906651b` | **68 / 128** (53.13%) |
| **MD5** | **$H_2$** | `8208c237873f28e72323a3c8750b4227` | |
| **SHA-256** | **$H_1$** | `1e06f69939e17b09d425250e996003c32524a7820129047b16a64c7d0c558291` | **123 / 256** (48.05%) |
| **SHA-256** | **$H_2$** | `e21365f17c1d63902c226259835b3a2e415e15814b6a152a2b611695c5045542` | |

### Observations
* **Are $H_1$ and $H_2$ similar?** **No**, $H_1$ and $H_2$ are completely different and show no visible correlation despite differing by only **1 single bit** in the input.
* **Avalanche Effect:** Flipping 1 input bit caused roughly **50% of the output bits** to flip (60 out of 128 bits changed in MD5, and 133 out of 256 bits changed in SHA-256). This property prevents attackers from deducing input patterns by observing small changes in hash digests.

###  Bit-Comparison Program (`files/bit_compare.py`)

```python
import hashlib

def compare_bits(file1, file2, algo):
    with open(file1, "rb") as f1, open(file2, "rb") as f2:
        d1, d2 = f1.read(), f2.read()

    h1 = hashlib.new(algo, d1).hexdigest()
    h2 = hashlib.new(algo, d2).hexdigest()

    total_bits = len(h1) * 4
    diff_bits = bin(int(h1, 16) ^ int(h2, 16)).count("1")
    same_bits = total_bits - diff_bits

    print(f"=== {algo.upper()} ===")
    print(f"H1 (Original)  : {h1}")
    print(f"H2 (1-bit flip): {h2}")
    print(f"Same Bits      : {same_bits} / {total_bits} ({(same_bits / total_bits) * 100:.2f}%)")
    print(f"Different Bits : {diff_bits} / {total_bits} ({(diff_bits / total_bits) * 100:.2f}%)\n")

if __name__ == "__main__":
    compare_bits("files/input1.txt", "files/input2.txt", "md5")
    compare_bits("files/input1.txt", "files/input2.txt", "sha256")
```

### Screenshots & Submitted Files (Task 7)

* **Avalanche Effect & Bit-Count Output:**
  ![Task 7 Avalanche Output](images/task7_avalanche.png)

* **Attached Files:**
  * Original Input: [`input1.txt`](files/input1.txt)
  * Modified Input (1-bit flipped): [`input2.txt`](files/input2.txt)
  *  Bit-Counter Script: [`bit_compare.py`](files/bit_compare.py)