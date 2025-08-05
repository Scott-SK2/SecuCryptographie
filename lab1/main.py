import sys
import string
import sanscle

# Import functions from caesar.py and substitution.py
from caesar import encrypt as caesar_encrypt, decrypt as caesar_decrypt, attack as caesar_attack, request_key
from substitution import encrypt as substitution_encrypt, decrypt as substitution_decrypt, request_substitution_key
from sanscle import genetic_algorithm, quadgrams

# File management functions
def read_from_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()

def write_to_file(content, file_path):
    with open(file_path, 'w', encoding='utf-8') as file:
        file.write(content)

def main():
    # Ask user for encryption method choice
    method_choice = input("Choose encryption method: 1 for Caesar, 2 for Substitution: ").strip()

    if method_choice == "1":
        # Caesar cipher
        caesar_key = request_key()
        text_file = "files_caesar/text_file.txt"
        text = read_from_file(text_file)
        encrypted_text = caesar_encrypt(text, caesar_key)
        encrypted_file = "files_caesar/encrypted_text.txt"
        write_to_file(encrypted_text, encrypted_file)

        # Ask for decryption method
        decrypt_choice = input("Choose decryption method: 1 for with key, 2 for attack: ").strip()
        if decrypt_choice == "1":
            decrypted_text = caesar_decrypt(encrypted_text, caesar_key)
            decrypted_file = "files_caesar/decrypted_text.txt"
        elif decrypt_choice == "2":
            decrypted_text = caesar_attack(encrypted_text)
            decrypted_file = "files_caesar/decrypted_without_key.txt"
        else:
            print("Invalid decryption choice.")
            sys.exit(1)

    elif method_choice == "2":
        # Substitution cipher
        substitution_key = request_substitution_key()
        text_file = "files_substitution/text_file.txt"
        text = read_from_file(text_file)
        encrypted_text = substitution_encrypt(text, substitution_key, string.ascii_uppercase)
        encrypted_file = "files_substitution/encrypted_text.txt"
        write_to_file(encrypted_text, encrypted_file)

        # Since substitution doesn't inherently support "attack", this choice is for consistency
        decrypt_choice = input("Decrypt with key? 1 for yes, 2 for no: ").strip()
        if decrypt_choice == "1":
            decrypted_text = substitution_decrypt(encrypted_text, substitution_key, string.ascii_uppercase)
            decrypted_file = "files_substitution/decrypted_text.txt"
        elif decrypt_choice == "2":
            alphabet = string.ascii_uppercase
            decrypted_text, best_key = genetic_algorithm(text, alphabet, quadgrams)
            print(f"Best key found: {best_key}")
            decrypted_file = "files_substitution/decrypted_without_key.txt"
        else:
            print("Invalid choice.")
            sys.exit(1)

    else:
        print("Invalid encryption method choice.")
        sys.exit(1)

    # Write the decrypted text to the appropriate file
    write_to_file(decrypted_text, decrypted_file)

if __name__ == "__main__":
    main()
