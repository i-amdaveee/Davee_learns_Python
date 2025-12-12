# Simple Caesar cipher: shift each lowercase letter by `shift` positions.
def caesar_cipher(text,shift):
 alphabet = "abcdefghijklmnopqrstuvwxyz"  # lowercase letters used for mapping
  # number of positions to rotate (positive shifts right)
# Create a rotated alphabet by slicing at `shift` and concatenating the two parts.
# Example: shift=1 -> 'bcdefghijklmnopqrstuvwxyza'
 shifted_alphabet = alphabet[shift:] + alphabet[:shift]  # fixed rotation
# Create a translation table mapping each original letter to its shifted counterpart.
# Only lowercase letters are mapped; other characters are left unchanged.
 translation_table = str.maketrans(alphabet, shifted_alphabet)
  # plaintext input to encrypt
 encrypted_text = text.translate(translation_table)  # apply mapping to produce ciphertext

 print(encrypted_text)  # prints: mjqqt btwqi

 
 
 
 
caesar_cipher("hello world",6)