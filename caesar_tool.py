import argparse #a standard Python library used to create Command Line Interfaces like -s
import sys 
import random
print("--- SCRIPT IS STARTING ---")
def caesar_cipher(text, shift, mode='encrypt'):
    result = []
    
    # If the mode is decrypt, it simply flips the shift to negative
    if mode == 'decrypt':
        shift = -shift
    for char in text:
        # Check if character is a letter If it's a number or symbol, leave it alone
        if char.isalpha():
            # Determine if it's uppercase (65) or lowercase (97)
            start = 65 if char.isupper() else 97
            
            shifted_char = chr((ord(char) - start + shift) % 26 + start)
            result.append(shifted_char)
        else:
            # If it's a number or symbol, leave it alone
            result.append(char)

    return "".join(result)
#This function is used when you don't know the key
#It prints every possible outcome so the human user can spot the meaningful sentence
def crack(text):
    print(f"\n[BRUTE FORCE ATTACK] Attempting all 26 shifts for: '{text}'\n")
    for shift in range(1, 26):
        attempt = caesar_cipher(text, shift, 'decrypt')
        print(f"Shift {-shift:02d}: {attempt}")

def main():
    parser = argparse.ArgumentParser(description="A Custom Caesar Cipher Tool")
    
    # Defining the arguments (flags)
    x = random.randint(1,25)
    parser.add_argument("text", help="The text you want to process")
    parser.add_argument("-s", "--shift", type=int, default=x, help="The shift key (default: 13)")
    parser.add_argument("-d", "--decrypt", action="store_true", help="Decrypt the text")
    parser.add_argument("-cf", "--crack", action="store_true", help="Brute force all possible shifts")
    
    # Parse the arguments
    args = parser.parse_args()

    if args.crack:
        # If the user used -cf or --crack, run the brute force tool
        crack(args.text)
    else:
        # Otherwise, decide if we are encrypting or decrypting
        mode = 'decrypt' if args.decrypt else 'encrypt'
        
        # Run the cipher function
        output = caesar_cipher(args.text, args.shift, mode)
        print(output)




if __name__ == "__main__":
    main()