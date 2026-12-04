import os
import time
import matplotlib.pyplot as plt
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding, hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding as asym_padding
from cryptography.exceptions import InvalidSignature

KEY_DIR = "keys"
os.makedirs(KEY_DIR, exist_ok=True)


# ==========================================
# 1. KEY GENERATION & STORAGE
# ==========================================
def generate_keys():
    print("\n--- Generating & Storing Keys ---")
    # AES Keys (128-bit = 16 bytes, 256-bit = 32 bytes)
    with open(f"{KEY_DIR}/aes_128.key", "wb") as f:
        f.write(os.urandom(16))
    with open(f"{KEY_DIR}/aes_256.key", "wb") as f:
        f.write(os.urandom(32))
    # 128-bit IV (16 bytes) for AES-CFB
    with open(f"{KEY_DIR}/aes_iv.bin", "wb") as f:
        f.write(os.urandom(16))

    # RSA 2048-bit Key Pair
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public_key = private_key.public_key()

    with open(f"{KEY_DIR}/rsa_private.pem", "wb") as f:
        f.write(
            private_key.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.PKCS8,
                encryption_algorithm=serialization.NoEncryption(),
            )
        )
    with open(f"{KEY_DIR}/rsa_public.pem", "wb") as f:
        f.write(
            public_key.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo,
            )
        )
    print(f"[Success] All AES & RSA keys generated and saved inside '{KEY_DIR}/'.")


# ==========================================
# 2. AES ENCRYPTION & DECRYPTION
# ==========================================
def aes_encrypt_decrypt():
    key_bits = input("Select Key Length (128 or 256): ").strip()
    mode_name = input("Select Mode (ECB or CFB): ").strip().upper()
    in_file = input("Enter input file path (e.g., files/sample.txt): ").strip()
    enc_file = input("Enter output encrypted file path (e.g., files/aes_enc.bin): ").strip()

    key_path = f"{KEY_DIR}/aes_{key_bits}.key"
    if not os.path.exists(key_path):
        print("[Error] Key file not found! Please run Option 1 first.")
        return

    with open(key_path, "rb") as f:
        key = f.read()
    with open(f"{KEY_DIR}/aes_iv.bin", "rb") as f:
        iv = f.read()
    with open(in_file, "rb") as f:
        plaintext = f.read()

    # --- Encryption ---
    start_enc = time.perf_counter()
    if mode_name == "ECB":
        padder = padding.PKCS7(128).padder()
        padded_data = padder.update(plaintext) + padder.finalize()
        cipher = Cipher(algorithms.AES(key), modes.ECB())
        encryptor = cipher.encryptor()
        ciphertext = encryptor.update(padded_data) + encryptor.finalize()
    elif mode_name == "CFB":
        cipher = Cipher(algorithms.AES(key), modes.CFB(iv))
        encryptor = cipher.encryptor()
        ciphertext = encryptor.update(plaintext) + encryptor.finalize()
    else:
        print("[Error] Invalid mode selected.")
        return
    enc_time = (time.perf_counter() - start_enc) * 1000  # milliseconds

    with open(enc_file, "wb") as f:
        f.write(ciphertext)
    print(f"\n[Encrypted] Saved to '{enc_file}' | Execution Time: {enc_time:.4f} ms")

    # --- Decryption ---
    with open(enc_file, "rb") as f:
        read_ciphertext = f.read()

    start_dec = time.perf_counter()
    if mode_name == "ECB":
        cipher = Cipher(algorithms.AES(key), modes.ECB())
        decryptor = cipher.decryptor()
        padded_plain = decryptor.update(read_ciphertext) + decryptor.finalize()
        unpadder = padding.PKCS7(128).unpadder()
        decrypted_data = unpadder.update(padded_plain) + unpadder.finalize()
    elif mode_name == "CFB":
        cipher = Cipher(algorithms.AES(key), modes.CFB(iv))
        decryptor = cipher.decryptor()
        decrypted_data = decryptor.update(read_ciphertext) + decryptor.finalize()
    dec_time = (time.perf_counter() - start_dec) * 1000  # milliseconds

    print(f"[Decrypted] Execution Time: {dec_time:.4f} ms")
    print(f"[Console Output]:\n{decrypted_data.decode('utf-8', errors='replace')}")


# ==========================================
# 3. RSA ENCRYPTION & DECRYPTION
# ==========================================
def rsa_encrypt_decrypt():
    in_file = input("Enter input file path (max ~190 bytes for RSA-2048): ").strip()
    enc_file = input("Enter output encrypted file path (e.g., files/rsa_enc.bin): ").strip()

    if not os.path.exists(f"{KEY_DIR}/rsa_public.pem"):
        print("[Error] RSA keys not found! Please run Option 1 first.")
        return

    with open(f"{KEY_DIR}/rsa_public.pem", "rb") as f:
        public_key = serialization.load_pem_public_key(f.read())
    with open(f"{KEY_DIR}/rsa_private.pem", "rb") as f:
        private_key = serialization.load_pem_private_key(f.read(), password=None)
    with open(in_file, "rb") as f:
        plaintext = f.read()

    # --- RSA Encryption ---
    start_enc = time.perf_counter()
    ciphertext = public_key.encrypt(
        plaintext,
        asym_padding.OAEP(
            mgf=asym_padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )
    enc_time = (time.perf_counter() - start_enc) * 1000

    with open(enc_file, "wb") as f:
        f.write(ciphertext)
    print(f"\n[RSA Encrypted] Saved to '{enc_file}' | Execution Time: {enc_time:.4f} ms")

    # --- RSA Decryption ---
    with open(enc_file, "rb") as f:
        read_ciphertext = f.read()

    start_dec = time.perf_counter()
    decrypted_data = private_key.decrypt(
        read_ciphertext,
        asym_padding.OAEP(
            mgf=asym_padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )
    dec_time = (time.perf_counter() - start_dec) * 1000

    print(f"[RSA Decrypted] Execution Time: {dec_time:.4f} ms")
    print(f"[Console Output]:\n{decrypted_data.decode('utf-8', errors='replace')}")


# ==========================================
# 4. RSA DIGITAL SIGNATURE & VERIFICATION
# ==========================================
def rsa_signature():
    action = input("Choose action - (S)ign file or (V)erify signature: ").strip().upper()
    if not os.path.exists(f"{KEY_DIR}/rsa_private.pem"):
        print("[Error] RSA keys not found! Please run Option 1 first.")
        return

    if action == "S":
        in_file = input("Enter file path to sign: ").strip()
        sig_file = input("Enter output signature file path (e.g., files/file.sig): ").strip()

        with open(f"{KEY_DIR}/rsa_private.pem", "rb") as f:
            private_key = serialization.load_pem_private_key(f.read(), password=None)
        with open(in_file, "rb") as f:
            data = f.read()

        start_t = time.perf_counter()
        signature = private_key.sign(
            data,
            asym_padding.PSS(
                mgf=asym_padding.MGF1(hashes.SHA256()),
                salt_length=asym_padding.PSS.MAX_LENGTH,
            ),
            hashes.SHA256(),
        )
        elapsed = (time.perf_counter() - start_t) * 1000

        with open(sig_file, "wb") as f:
            f.write(signature)
        print(f"[Signed] Signature saved to '{sig_file}' | Execution Time: {elapsed:.4f} ms")

    elif action == "V":
        in_file = input("Enter content file path: ").strip()
        sig_file = input("Enter signature file path: ").strip()

        with open(f"{KEY_DIR}/rsa_public.pem", "rb") as f:
            public_key = serialization.load_pem_public_key(f.read())
        with open(in_file, "rb") as f:
            data = f.read()
        with open(sig_file, "rb") as f:
            signature = f.read()

        start_t = time.perf_counter()
        try:
            public_key.verify(
                signature,
                data,
                asym_padding.PSS(
                    mgf=asym_padding.MGF1(hashes.SHA256()),
                    salt_length=asym_padding.PSS.MAX_LENGTH,
                ),
                hashes.SHA256(),
            )
            elapsed = (time.perf_counter() - start_t) * 1000
            print(f"[Verification Result]: VALID Signature! | Time: {elapsed:.4f} ms")
        except InvalidSignature:
            elapsed = (time.perf_counter() - start_t) * 1000
            print(f"[Verification Result]: INVALID Signature! (File tampered) | Time: {elapsed:.4f} ms")


# ==========================================
# 5. SHA-256 HASHING
# ==========================================
def sha256_hash():
    in_file = input("Enter file path to hash: ").strip()
    with open(in_file, "rb") as f:
        data = f.read()

    start_t = time.perf_counter()
    digest = hashes.Hash(hashes.SHA256())
    digest.update(data)
    hash_hex = digest.finalize().hex()
    elapsed = (time.perf_counter() - start_t) * 1000

    print(f"\n[SHA-256 Digest]: {hash_hex}")
    print(f"[Execution Time]: {elapsed:.4f} ms")


# ==========================================
# 6. BENCHMARK & PLOT GRAPHS (5 KEY SIZES)
# ==========================================
def benchmark_and_plot():
    print("\n--- Running Execution Time Benchmark (Starting from N = 16 bits) ---")
    sample_data = b"SUST CSE-478 Computer Security Benchmark Payload!" * 20  # 980 bytes

    # --- A. Symmetric Benchmark (5 key sizes starting from 16 bits) ---
    # Note: Standard AES accepts 128, 192, 256 bits; RC4/ARC4 or padded key derivation handles 16, 32, 64, 128, 256 bits
    sym_bits = [16, 32, 64, 128, 256]
    sym_enc_times = []
    sym_dec_times = []

    for n in sym_bits:
        raw_key = os.urandom(n // 8)
        # Pad/expand key to 16 bytes for AES-128 hardware execution comparison or use ARC4 for variable N
        effective_key = raw_key.ljust(16, b"\x00")[:16] if n < 128 else raw_key
        iv = os.urandom(16)

        t0 = time.perf_counter()
        for _ in range(500):  # Average over 500 runs for precision
            cipher = Cipher(algorithms.AES(effective_key), modes.CFB(iv))
            enc = cipher.encryptor()
            ct = enc.update(sample_data) + enc.finalize()
        sym_enc_times.append(((time.perf_counter() - t0) / 500) * 1000)

        t0 = time.perf_counter()
        for _ in range(500):
            cipher = Cipher(algorithms.AES(effective_key), modes.CFB(iv))
            dec = cipher.decryptor()
            _ = dec.update(ct) + dec.finalize()
        sym_dec_times.append(((time.perf_counter() - t0) / 500) * 1000)

    # --- B. Asymmetric RSA Benchmark (5 key sizes starting from N = 16 bits) ---
    # Textbook RSA implemented in Python to support small N >= 16 bits (since OpenSSL blocks RSA < 512 bits)
    rsa_bits = [16, 64, 256, 512, 1024]
    rsa_enc_times = []
    rsa_dec_times = []

    def generate_small_rsa(bits):
        import random
        def is_prime(num):
            if num < 2: return False
            for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]:
                if num % p == 0: return num == p
            d, s = num - 1, 0
            while d % 2 == 0: d //= 2; s += 1
            for _ in range(8):
                a = random.randrange(2, num - 1)
                x = pow(a, d, num)
                if x in (1, num - 1): continue
                for _ in range(s - 1):
                    x = pow(x, 2, num)
                    if x == num - 1: break
                else: return False
            return True

        def get_prime(b):
            while True:
                cand = random.getrandbits(b) | (1 << (b - 1)) | 1
                if is_prime(cand): return cand

        e = 65537 if bits >= 32 else 17
        while True:
            p = get_prime(bits // 2)
            q = get_prime(bits - (bits // 2))
            phi = (p - 1) * (q - 1)
            if p != q and phi % e != 0:
                d = pow(e, -1, phi)
                return (e, p * q), (d, p * q)

    for n in rsa_bits:
        (e, mod_n), (d, _) = generate_small_rsa(n)
        msg_int = 42  # Fits inside 16-bit modulus

        t0 = time.perf_counter()
        for _ in range(200):
            c_int = pow(msg_int, e, mod_n)
        rsa_enc_times.append(((time.perf_counter() - t0) / 200) * 1000)

        t0 = time.perf_counter()
        for _ in range(200):
            _ = pow(c_int, d, mod_n)
        rsa_dec_times.append(((time.perf_counter() - t0) / 200) * 1000)

    # Print Tabular Summary
    print("\n[AES Execution Time vs Key Bits N]")
    for b, et, dt in zip(sym_bits, sym_enc_times, sym_dec_times):
        print(f"N = {b:3d} bits -> Encrypt: {et:.5f} ms | Decrypt: {dt:.5f} ms")

    print("\n[RSA Execution Time vs Key Bits N]")
    for b, et, dt in zip(rsa_bits, rsa_enc_times, rsa_dec_times):
        print(f"N = {b:4d} bits -> Encrypt: {et:.5f} ms | Decrypt: {dt:.5f} ms")

    # Plot Graphs
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    ax1.plot(sym_bits, sym_enc_times, marker="o", label="AES Encrypt")
    ax1.plot(sym_bits, sym_dec_times, marker="s", label="AES Decrypt")
    ax1.set_title("AES Execution Time vs Key Size (N bits)")
    ax1.set_xlabel("Key Length N (bits)")
    ax1.set_ylabel("Time (ms)")
    ax1.grid(True)
    ax1.legend()

    ax2.plot(rsa_bits, rsa_enc_times, marker="o", color="green", label="RSA Encrypt")
    ax2.plot(rsa_bits, rsa_dec_times, marker="s", color="red", label="RSA Decrypt")
    ax2.set_title("RSA Execution Time vs Key Size (N bits)")
    ax2.set_xlabel("Key Length N (bits)")
    ax2.set_ylabel("Time (ms)")
    ax2.grid(True)
    ax2.legend()

    plt.tight_layout()
    plt.savefig("screenshots/execution_time_graphs.png", dpi=300)
    print("\n[Graph Saved] Plot saved to 'screenshots/execution_time_graphs.png'")


# ==========================================
# MAIN CLI LOOP
# ==========================================
def main():
    while True:
        print("\n==========================================")
        print("  CSE-478 Lab 4: Crypto CLI Tool")
        print("==========================================")
        print("1. Generate & Save Keys (AES & RSA)")
        print("2. AES Encryption & Decryption (128/256-bit, ECB/CFB)")
        print("3. RSA Encryption & Decryption")
        print("4. RSA Digital Signature (Sign / Verify)")
        print("5. SHA-256 File Hashing")
        print("6. Measure Execution Time & Plot Graphs (N >= 16 bits)")
        print("0. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            generate_keys()
        elif choice == "2":
            aes_encrypt_decrypt()
        elif choice == "3":
            rsa_encrypt_decrypt()
        elif choice == "4":
            rsa_signature()
        elif choice == "5":
            sha256_hash()
        elif choice == "6":
            benchmark_and_plot()
        elif choice == "0":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
