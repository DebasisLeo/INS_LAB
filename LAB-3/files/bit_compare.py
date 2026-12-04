import hashlib

def compare_bits(file1, file2, algo):
    with open(file1, "rb") as f1, open(file2, "rb") as f2:
        d1, d2 = f1.read(), f2.read()

    h1 = hashlib.new(algo, d1).hexdigest()
    h2 = hashlib.new(algo, d2).hexdigest()

    total_bits = len(h1) * 4
    # XOR produces 1 where bits differ, and 0 where bits are identical
    diff_bits = bin(int(h1, 16) ^ int(h2, 16)).count("1")
    same_bits = total_bits - diff_bits

    print(f"=== {algo.upper()} ===")
    print(f"H1 (Original) : {h1}")
    print(f"H2 (1-bit flip): {h2}")
    print(f"Same Bits     : {same_bits} / {total_bits} ({(same_bits / total_bits) * 100:.2f}%)")
    print(f"Different Bits: {diff_bits} / {total_bits} ({(diff_bits / total_bits) * 100:.2f}%)\n")

if __name__ == "__main__":
    compare_bits("files/input1.txt", "files/input2.txt", "md5")
    compare_bits("files/input1.txt", "files/input2.txt", "sha256")
