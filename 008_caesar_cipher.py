# Day 8 Exercise: CAESAR CIPHER

# Alphabet list for Caesar cipher
alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
            'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

# Function to encrypt or decrypt the original text using Caesar cipher
def caesar(original_text, shift_amount, encode_or_decode):
    cipher_text = ""
    for char in original_text:
        if encode_or_decode == "decode":
            shift_amount *= -1
        cipher_text += alphabet[(alphabet.index(char) + shift_amount) % len(alphabet)]
    print(f"The {encode_or_decode}d text is: {cipher_text}")

# Variable to store direction, text and shift amount
direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
text = input("Type your message:\n").upper()
shift = int(input("Type the shift number:\n"))

# Calling the caesar function based on the direction
caesar(encode_or_decode = direction, original_text = text, shift_amount = shift)