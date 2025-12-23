# Threshold Proxy Re-encryption Scheme

## Overview

This project implements a basic Threshold Proxy Re-encryption Scheme in Python. The scheme allows a proxy to re-encrypt a ciphertext from one key to another without accessing the plaintext. A threshold of proxies must collaborate to re-encrypt the ciphertext, ensuring that no single proxy can perform the re-encryption alone.

## Features

- **Key Generation**: Generates RSA key pairs for users and proxies.
- **Threshold Splitting**: Splits a private key into shares, requiring a subset of them to re-encrypt.
- **Proxy Re-encryption**: Allows a proxy to re-encrypt ciphertexts with a re-encryption key.
- **Encryption/Decryption**: Encrypts and decrypts messages using RSA keys.

## Requirements

- Python 3.x
- `cryptography` library

## Installation

1. **Clone the repository**:

   ```bash
   git clone https://github.com/messedupmohit/ThresholdProxyReEncryptionScheme.git
   cd ThresholdProxyReEncryptionScheme
   ```

2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the project**:
   ```bash
   python main.py
   ```

## Project Structure

.
├── main.py
├── encryption.py
├── reencryption.py
├── proxy.py
├── threshold.py
├── README.md
└── requirements.txt
