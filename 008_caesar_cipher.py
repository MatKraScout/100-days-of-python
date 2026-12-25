# Day 8 Exercise: CAESAR CIPHER
print('''
d#&B8@#8                                         dS&
%B$PPPPP                                         8%B
@%&                           dBP                #SB
%$&S@8$b,   ,d&SB$b   ,d8SBb d&P    S@B   %8@  %B%B8&S@B
""""Y#S$b  dB8P""Y"  d@#P"" d$P #b  B$8   &B#  ""$&S""""
      $B&  @S8       #$%   d8P %$@  #$S   &#@    $S8
      %S#  &%#       8$#  dBP  S$&  @8B   #@S    8$S
b,,,,d&$P  Y8%b,,d,  Y&b d$P ,,%8P  Y#Sb,,%@8    Y&$b,,
`YS%@&P'    `Y#B@$P   ` dSP dB%&P'  `YBSP"%B@    `Y$%&P
                       d8P\n''')


# Alphabet list for Caesar cipher
alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
            'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

# Function to encrypt or decrypt the original text using Caesar cipher
def caesar(original_text, shift_amount, encode_or_decode):
    cipher_text = ""
    if encode_or_decode == "decode":
        shift_amount *= -1
    for char in original_text:
        if char in alphabet:
            cipher_text += alphabet[(alphabet.index(char) + shift_amount) % len(alphabet)]
        else:
            cipher_text += char
    print(f"The {encode_or_decode}d text is: {cipher_text}\n")

def run_caesar_cipher():
    while True:
        # Variable to store direction, text and shift amount
        direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
        text = input("Type your message:\n").upper()
        shift = int(input("Type the shift number:\n"))

        # Calling the caesar function based on the direction
        caesar(encode_or_decode=direction, original_text=text, shift_amount=shift)

        rerun = input("Type 'yes' if you want to go again. Otherwise type 'no'.\n").lower()
        if rerun != "yes":
            print("Goodbye!")
            break

# Calling the caesar function based on the direction
run_caesar_cipher()