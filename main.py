# ==========================================
# File Encryptor Tool
# Author: Mohap Taha
# Language: Python
# Description:
#   Encrypt and decrypt files using Fernet (AES)
#   Educational & Ethical purposes only
# ==========================================

from cryptography.fernet import Fernet
import os

# Generate encryption key
def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)

# Load existing key
def load_key():
    return open("secret.key", "rb").read()

# Encrypt file
def encrypt_file(filename, key):
    fernet = Fernet(key)
    with open(filename, "rb") as file:
        original = file.read()
    encrypted = fernet.encrypt(original)
    with open(filename, "wb") as encrypted_file:
        encrypted_file.write(encrypted)

# Decrypt file
def decrypt_file(filename, key):
    fernet = Fernet(key)
    with open(filename, "rb") as file:
        encrypted = file.read()
    decrypted = fernet.decrypt(encrypted)
    with open(filename, "wb") as decrypted_file:
        decrypted_file.write(decrypted)

def main():
    print("================================")
    print(" File Encryptor Tool 🔐")
    print("================================")

    if not os.path.exists("secret.key"):
        generate_key()
        print("[+] Encryption key generated.")

    key = load_key()

    choice = input("Choose (E)ncrypt or (D)ecrypt: ").lower()
    filename = input("Enter file name: ")

    if choice == "e":
        encrypt_file(filename, key)
        print("[+] File encrypted successfully.")
    elif choice == "d":
        decrypt_file(filename, key)
        print("[+] File decrypted successfully.")
    else:
        print("[-] Invalid choice.")

if __name__ == "__main__":
    main()
