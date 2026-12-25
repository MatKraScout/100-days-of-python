# Day 8 Exercise: CAESAR CIPHER

# Alphabet list for Caesar cipher
alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
            'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

# Function to encrypt the original text using Caesar cipher
def encrypt(original_text, shift_amount):
    encrypted_text = ""
    for char in original_text:
        encrypted_text += alphabet[(alphabet.index(char) + shift_amount) % len(alphabet)]
    print(f"The encoded text is: {encrypted_text}")

def decrypt(encrypted_text, shift_amount):
    decrypted_text = ""
    for char in encrypted_text:
        decrypted_text += alphabet[(alphabet.index(char) - shift_amount) % len(alphabet)]
    print(f"The decoded text is: {decrypted_text}")

# Variable to store direction, text and shift amount
direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
text = input("Type your message:\n").upper()
shift = int(input("Type the shift number:\n"))

# Calling the encrypt function based on the direction
if direction == "encode":
    encrypt(original_text = text, shift_amount = shift)
elif direction == "decode":
    decrypt(encrypted_text = text, shift_amount = shift)
else:
    print("Invalid direction. Please type 'encode' or 'decode'.")