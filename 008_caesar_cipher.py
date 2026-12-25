# Function to encrypt the original text using Caesar cipher
def encrypt(original_text, shift_amount):
    alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
                'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    encrypted_text = ""
    for char in original_text:
        encrypted_text += alphabet[(alphabet.index(char) + shift_amount) % len(alphabet)]
    print(f"The encoded text is: {encrypted_text}")

# Variable to store direction, text and shift amount
direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
text = input("Type your message:\n").upper()
shift = int(input("Type the shift number:\n"))

# Calling the encrypt function based on the direction
if direction == "encode":
    encrypt(original_text = text, shift_amount = shift)