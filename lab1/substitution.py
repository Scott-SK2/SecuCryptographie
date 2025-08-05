import string

default_key = 'LFWOAYUISVKMNXPBDCRJTQEGHZ' 
alphabet = string.ascii_uppercase

def request_substitution_key():
    # Ask the user to enter a key or use the default key
    user_key_input = input(f"Enter a substitution key or press Enter to use the default key ({default_key}): ")
    key = user_key_input.upper() if user_key_input.strip() != "" else default_key

    # Make sure the key is a valid permutation of the alphabet
    if len(key) != len(alphabet) or not set(key) == set(alphabet):
        print("Invalid key supplied. Using default key.")
        key = default_key

    return key
    
# File management
def read_from_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()

def write_to_file(content, file_path):
    with open(file_path, 'w', encoding='utf-8') as file:
        file.write(content)

# Encrypt a text with the sibtitution cipher with the key
def encrypt(text, key, alphabet):
    encrypted_text = ''
    for char in text.upper():
        if char in alphabet:
            index = alphabet.index(char)  
            encrypted_text += key[index]  
        else:
            encrypted_text += char  
    return encrypted_text

# Decryt a text that we encrpted with sibtitution cipher with the key
def decrypt(text, key, alphabet):
    decrypted_text = ''
    for char in text.upper():
        if char in key:
            index = key.index(char)  
            decrypted_text += alphabet[index]  
        else:
            decrypted_text += char 
    return decrypted_text
