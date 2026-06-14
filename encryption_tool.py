from cryptography.fernet import Fernet

# Generate Key
def generate_key():
    key = Fernet.generate_key()

    with open("secret.key", "wb") as key_file:
        key_file.write(key)

    print("Encryption key generated and saved as secret.key")


# Load Key
def load_key():
    with open("secret.key", "rb") as key_file:
        return key_file.read()


# Encrypt File
def encrypt_file(filename):
    key = load_key()
    f = Fernet(key)

    with open(filename, "rb") as file:
        file_data = file.read()

    encrypted_data = f.encrypt(file_data)

    with open(filename + ".encrypted", "wb") as file:
        file.write(encrypted_data)

    print(f"{filename} encrypted successfully.")


# Decrypt File
def decrypt_file(filename):
    key = load_key()
    f = Fernet(key)

    with open(filename, "rb") as file:
        encrypted_data = file.read()

    decrypted_data = f.decrypt(encrypted_data)

    output_filename = filename.replace(".encrypted", "")

    with open(output_filename, "wb") as file:
        file.write(decrypted_data)

    print(f"{filename} decrypted successfully.")


while True:
    print("\n===== Advanced Encryption Tool =====")
    print("1. Generate Key")
    print("2. Encrypt File")
    print("3. Decrypt File")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        generate_key()

    elif choice == "2":
        filename = input("Enter file name to encrypt: ")
        encrypt_file(filename)

    elif choice == "3":
        filename = input("Enter file name to decrypt: ")
        decrypt_file(filename)

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid choice.")