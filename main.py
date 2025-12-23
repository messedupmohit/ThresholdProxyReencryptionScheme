from encryption import generate_key_pair, encrypt, decrypt, serialize_private_key, deserialize_private_key
from proxy import proxy_reencryption

def main():
    print("Select an option:")
    print("1. Encrypt a message")
    print("2. Decrypt a message")
    
    choice = input("Enter your choice (1 or 2): ")

    if choice == "1":
        # Option to encrypt a message
        message = input("Enter the message to encrypt: ")
        private_key, public_key = generate_key_pair()
        ciphertext = encrypt(message, public_key)
        serialized_private_key = serialize_private_key(private_key)
        print(f"Ciphertext: {ciphertext}")
        print(f"Your private key for decryption is: {serialized_private_key}")

    elif choice == "2":
        # Option to decrypt a message
        ciphertext = input("Enter the ciphertext to decrypt: ")
        pem_private_key = input("Enter your private key for decryption: ")
        private_key = deserialize_private_key(pem_private_key)
        try:
            decrypted_message = decrypt(ciphertext, private_key)
            print(f"Decrypted message: {decrypted_message.decode('utf-8')}")
        except ValueError as e:
            print("Decryption failed:", e)
    else:
        print("Invalid choice. Please select either 1 or 2.")

if __name__ == "__main__":
    main()
