# Password_Gen

A simple Python-based deterministic password generator.

---

## 🔐 What we offer

### 🟢 Normal.py
A simple script that relies only on Python built-in modules to generate passwords.

- No external dependencies required
- Lightweight and portable
- Ideal for basic use cases

#### Interactive [Demo](https://www.programiz.com/online-compiler/85rrOT5GmVLeq) on Programiz

---

### 🟡 Adv/Crypto.py
A more advanced password generator using the `cryptography` library.

- Uses PBKDF2-based key derivation
- Optionally copies password to clipboard using `pyperclip`
- More secure than the basic version

---

### 🔴 Adv/Argon.py
Uses `argon2-cffi` for memory-hard password generation.

- Stronger resistance against brute-force attacks
- Heavier dependency requirements
- May require system-level libraries depending on OS

---

## ⚠️ Note

- Please refer to the documentation inside each advanced module for setup details.
- Before running any advanced script, ensure all dependencies are installed using the appropriate `requirements.txt` file.



Example:
```bash
pip install -r requirements-crypto.txt
```
