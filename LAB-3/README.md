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
| ![Original](images/pic_original.png) | ![ECB](images/pic_ecb.png) | ![CBC](images/pic_cbc.png) |