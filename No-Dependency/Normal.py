import argparse
import hashlib
import string

SYMBOLS = "!@#$%^&*()-_=+[]{};:,.?/"

def generate_password(phrase, seed, site=""):
    data = f"{phrase}|{seed}|{site}"
    hash_bytes = hashlib.sha256(data.encode()).digest()

    base = list(phrase.replace(" ", ""))
    if not base:
        base = list("defaultpassword")

    password = []

    for i, ch in enumerate(base):
        byte = hash_bytes[i % len(hash_bytes)]

        if ch.isalpha():
            ch = ch.upper() if byte % 2 == 0 else ch.lower()

        password.append(ch)

    password.insert(hash_bytes[0] % len(password), str(hash_bytes[1] % 10))
    password.insert(hash_bytes[2] % len(password), SYMBOLS[hash_bytes[3] % len(SYMBOLS)])

    return "".join(password)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Deterministic Password Generator")

    parser.add_argument("--phrase", required=False)
    parser.add_argument("--seed", required=False)
    parser.add_argument("--site", default="")

    args = parser.parse_args()

    # fallback for missing CLI args in case
    phrase = args.phrase or input("Phrase: ")
    seed = args.seed or input("Seed: ")
    site = args.site or input("Site (optional): ")

    print("\nGenerated Password:\n", generate_password(phrase, seed, site))

