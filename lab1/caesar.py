import sys 
import string
from collections import Counter

# File management
def read_from_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()

def write_to_file(content, file_path):
    with open(file_path, 'w', encoding='utf-8') as file:
        file.write(content)

# expected frequencies for each letter in the English alphabet
letterFrequency = {'a': 8.167, 'b': 1.492, 'c': 2.782, 'd' : 4.253, 'e': 12.702, 'f': 2.228, 'g': 2.015, 'h': 6.094, 'i': 6.966, 'j': 0.253, 'k': 1.772, 'l': 4.025, 'm': 2.406, 'n': 6.749, 'o': 7.507, 'p': 1.929, 'q': 0.095, 'r': 5.987, 's': 6.327, 't': 9.056, 'u': 2.758, 'v': 0.978, 'w': 2.360, 'x': 0.250, 'y': 1.974, 'z': 0.074}


# To encrypt a text, we need to move forward with the offset (key).
def encrypt(text, key):
    result = ""
    for char in text:

        if (char.isupper()):
            result += chr((ord(char) + key - ord('A')) % 26 + ord('A'))

        elif(char.islower()):
            result += chr((ord(char) + key - ord('a')) % 26 + ord('a'))

        else:
            result += " "
    return result

def decrypt(text, key):
    return encrypt(text, -key)

def attack(text):
    result = ""
    lowestChiSquare = float('inf')  # Initialize with a high value
    for key in range(25):
        # Try all possibility of the key
        decrypted_text = decrypt(text, key)

        chi_square_value = chiSquare(decrypted_text)

        if chi_square_value < lowestChiSquare:
            result = decrypted_text
            lowestChiSquare = chi_square_value
    return result

# calcule the chi square of the given text
def chiSquare(text):
    # Remove whitespace and convert text to lowercase
    text = text.lower().replace(" ", "")

    letter_counts = {letter: text.count(letter) for letter in string.ascii_lowercase}
    
    total_characters = sum(letter_counts.values())

    chi_square_value = 0
    for letter in string.ascii_lowercase:
        observed_frequency = letter_counts[letter]
        chi_square_value += ((observed_frequency - letterFrequency[letter]) ** 2) / letterFrequency[letter]
    
    return chi_square_value

# Read text file
text_file = "files_caesar/text_file.txt"
text_file_r = read_from_file(text_file)

def request_key(default_key=4):
    while True:
        key_input = input(f"Enter a key (between 1 and 25) or press Enter to use the default key ({default_key}): ")
        if key_input == "":
            return default_key
        try:
            key = int(key_input)
            if 1 <= key <= 25:
                return key
            else:
                print("The key must be between 1 and 25.")
        except ValueError:
            print("The key must be an integer.")
