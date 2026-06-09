import argparse
import sys

# ---------------------------
# Optional dependency
# ---------------------------

try:
    import pyperclip
    CLIPBOARD = True
except ImportError:
    print("""
pyperclip not found.
Clipboard feature disabled.
Install with:
    pip install pyperclip
""")
    CLIPBOARD = False

# ---------------------------
# Required dependency
# ---------------------------

try:
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.backends import default_backend
except ImportError:
    print("""
Missing dependency: cryptography

Install it using:
    pip install -r requirements-crypto.txt
or:
    pip install cryptography
""")
    sys.exit(1)


SYMBOLS = "!@#$%^&*()-_=+[]{};:,.?/"


# -----------------------------
# Key Derivation
# -----------------------------
def derive_key(data: str, salt: str, length: int = 32) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=length,
        salt=salt.encode(),
        iterations=120_000,
        backend=default_backend()
    )
    return kdf.derive(data.encode())


# -----------------------------
# Password Generation
# -----------------------------
def generate_password(phrase: str, seed: str, site: str = "") -> str:
    data = f"{phrase}|{seed}|{site}"
    salt = site if site else seed

    key = derive_key(data, salt)

    # Base structure from phrase
    base = list(phrase.replace(" ", ""))
    if not base:
        base = list("defaultpassword")

    password = []

    for i, ch in enumerate(base):
        byte = key[i % len(key)]

        if ch.isalpha():
            ch = ch.upper() if byte % 2 == 0 else ch.lower()

        password.append(ch)

    # Ensure at least one number
    password.insert(
        key[0] % len(password),
        str(key[1] % 10)
    )

    # Ensure at least one symbol
    password.insert(
        key[2] % len(password),
        SYMBOLS[key[3] % len(SYMBOLS)]
    )

    final_password = "".join(password)

    if CLIPBOARD:
        pyperclip.copy(final_password)

    return final_password


# -----------------------------
# CLI
# -----------------------------
def main():
    parser = argparse.ArgumentParser(
        description="Deterministic Crypto Password Generator (PBKDF2-based)"
    )

    parser.add_argument("--phrase", help="Base phrase")
    parser.add_argument("--seed", help="Secret seed")
    parser.add_argument("--site", default="", help="Optional site name")

    args = parser.parse_args()

    phrase = args.phrase or input("Phrase: ")
    seed = args.seed or input("Seed: ")
    site = args.site or input("Site (optional): ")

    result = generate_password(phrase, seed, site)

    print("\nGenerated Password:\n")
    print(result)
    if CLIPBOARD:
        print("\nCopied to clipboard 📋")


if __name__ == "__main__":
    main()
