# 🔐 File Protection Utility

### Protect Your Files. Control Your Access. Secure Your Data.

A Python-based cybersecurity application that encrypts files using password-based encryption and restores them whenever authorized access is required.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.14-blue?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Security-Encryption-success?style=for-the-badge&logo=letsencrypt&logoColor=white"/>
  <img src="https://img.shields.io/badge/Library-Cryptography-purple?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Project-Cybersecurity-black?style=for-the-badge"/>
</p>

---

## 🚀 Overview

File Protection Utility is a simple yet practical cybersecurity project developed using Python. It helps users protect confidential files by converting their contents into an encrypted format.

Users can restore their original files by providing the correct password.

## ✨ Key Features

| Feature | Description |
|---|---|
| 🔒 File Encryption | Converts original files into protected files |
| 🔑 Password Protection | Uses a password to generate an encryption key |
| 🔓 File Decryption | Restores encrypted files using the correct password |
| 🛡️ Data Security | Helps prevent unauthorized access |
| 📁 File Handling | Reads and writes files in binary format |
| ⚡ Simple Interface | Easy-to-use command-line menu |

## 🛠️ Technologies Used

- **Python** – Core programming language
- **Cryptography** – Secure encryption library
- **Fernet** – Symmetric authenticated encryption
- **PBKDF2** – Password-based key derivation
- **File Handling** – Reading and writing file contents

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/kavipriya0407/File-Protection-Utility.git
```

**2. Open the project folder**

```bash
cd File-Protection-Utility
```

**3. Install the required library**

```bash
python -m pip install cryptography
```

## ▶️ Run the Project

```bash
python file_protection.py
```

### Application Menu

```text
==============================
     FILE PROTECTION UTILITY
==============================

1. Encrypt File
2. Decrypt File
3. Exit

Enter your choice:
```

## 🔐 How It Works

**Encryption Process**

1. Select the Encrypt File option.
2. Enter the file path.
3. Create a password.
4. The application generates a secure encryption key.
5. The encrypted file is saved with a `.locked` extension.

**Decryption Process**

1. Select the Decrypt File option.
2. Enter the protected file path.
3. Provide the original password.
4. The application verifies and decrypts the file.
5. The restored file is saved with a `.restored` extension.

## 📂 Project Structure

```text
File-Protection-Utility/
│
├── file_protection.py
└── README.md
```

## 🎯 Learning Outcomes

- Understanding file encryption and decryption
- Learning password-based key generation
- Implementing secure file handling
- Understanding data confidentiality
- Exploring practical cybersecurity concepts

## ⚠️ Security Notes

- Keep your encryption password safe.
- Never share confidential passwords.
- Keep a backup of original files.
- The application does not automatically delete original files.

## 🔮 Future Enhancements

- Graphical User Interface (GUI)
- Multiple file and folder encryption
- Password strength validation
- File integrity verification
- Secure key management

## 👩‍💻 Developer

**Kavipriya E**

B.Tech – Artificial Intelligence and Data Science

[![GitHub](https://img.shields.io/badge/GitHub-kavipriya0407-black?style=for-the-badge&logo=github)](https://github.com/kavipriya0407)

---

<p align="center">
  🔐 <b>Securing Data, One File at a Time.</b>
  <br/>
  <i>Built with Python and a passion for Cybersecurity.</i>
</p>