import string
import random

# Caesar Cipher
def caesar_encrypt(text, key):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + key) % 26 + base)
        else:
            result += char
    return result

def caesar_decrypt(text, key):
    return caesar_encrypt(text, -key)

# Substitution Cipher
def generate_substitution_key():
    chars = string.ascii_letters + string.digits + string.punctuation + " "
    shuffled = list(chars)
    random.shuffle(shuffled)
    return dict(zip(chars, shuffled)), dict(zip(shuffled, chars))

def substitution_encrypt(text, sub_key):
    return ''.join(sub_key.get(c, c) for c in text)

def substitution_decrypt(text, reverse_key):
    return ''.join(reverse_key.get(c, c) for c in text)

# Multi-layer Encryption
def multi_layer_encrypt(text, shift_key, sub_key):
    step1 = caesar_encrypt(text, shift_key)
    return substitution_encrypt(step1, sub_key)

def multi_layer_decrypt(text, shift_key, reverse_key):
    step1 = substitution_decrypt(text, reverse_key)
    return caesar_decrypt(step1, shift_key)

# Demo
if __name__ == "__main__":
    message = "Hello, World! 123"
    shift_key = 3
    sub_key, reverse_key = generate_substitution_key()

    encrypted = multi_layer_encrypt(message, shift_key, sub_key)
    decrypted = multi_layer_decrypt(encrypted, shift_key, reverse_key)

    print("Original:", message)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypted)