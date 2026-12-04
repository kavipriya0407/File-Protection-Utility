
import os
import base64
import getpass
from pathlib import Path

from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


def generate_key(password, salt):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=600000
    )

    key = base64.urlsafe_b64encode(
        kdf.derive(password.encode())
    )

    return Fernet(key)


def encrypt_file():

    file_path = input("Enter file path: ")

    if not os.path.isfile(file_path):
        print("File not found!")
        return

    password = getpass.getpass("Create password: ")

    if not password:
        print("Password cannot be empty!")
        return

    with open(file_path, "rb") as file:
        data = file.read()

    salt = os.urandom(16)

    cipher = generate_key(password, salt)

    encrypted_data = cipher.encrypt(data)

    output_path = file_path + ".locked"

    with open(output_path, "wb") as file:
        file.write(b"FPU1" + salt + encrypted_data)

    print("\nFile encrypted successfully!")
    print("Protected file:", output_path)


def decrypt_file():

    file_path = input("Enter protected file path: ")

    if not os.path.isfile(file_path):
        print("File not found!")
        return

    password = getpass.getpass("Enter password: ")

    try:
        with open(file_path, "rb") as file:
            content = file.read()

        if not content.startswith(b"FPU1"):
            print("Invalid protected file!")
            return

        salt = content[4:20]
        encrypted_data = content[20:]

        cipher = generate_key(password, salt)

        decrypted_data = cipher.decrypt(encrypted_data)

        output_path = file_path[:-7] + ".restored"

        with open(output_path, "wb") as file:
            file.write(decrypted_data)

        print("\nFile restored successfully!")
        print("Restored file:", output_path)

    except Exception:
        print("Incorrect password or corrupted file!")


while True:

    print("\n==============================")
    print("     FILE PROTECTION UTILITY")
    print("==============================")
    print("1. Encrypt File")
    print("2. Decrypt File")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        encrypt_file()

    elif choice == "2":
        decrypt_file()

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
