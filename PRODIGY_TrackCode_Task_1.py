def encrypt(text, shift):
    """
    Encrypts a given text using the Caesar cipher.
    Args:
        text (str): The text to be encrypted.
        shift (int): The shift value (key) for encryption.
    Returns:
        str: The encrypted text.
    """
    encrypted_text = ""
    for char in text:
        if 'a' <= char <= 'z':
            # Handle lowercase letters
            shifted_char = chr(((ord(char) - ord('a') + shift) % 26) + ord('a'))
            encrypted_text += shifted_char
        elif 'A' <= char <= 'Z':
            # Handle uppercase letters
            shifted_char = chr(((ord(char) - ord('A') + shift) % 26) + ord('A'))
            encrypted_text += shifted_char
        else:
            # Keep non-alphabetic characters unchanged
            encrypted_text += char
    return encrypted_text

def decrypt(text, shift):
    """
    Decrypts a given text that was encrypted with the Caesar cipher.
    Args:
        text (str): The text to be decrypted.
        shift (int): The shift value (key) used for encryption.
    Returns:
        str: The decrypted text.
    """
    # Decryption is just encryption with a negative shift
    return encrypt(text, -shift)

def main():
    """
    Main function to run the Caesar cipher program.
    """
    print("Welcome to the Caesar Cipher Program!")

    while True:
        mode = input("Would you like to (e)ncrypt or (d)ecrypt? Or (q)uit? ").lower()
        if mode == 'q':
            print("Thank you for using the Caesar Cipher Program. Goodbye!")
            break
        elif mode not in ['e', 'd']:
            print("Invalid input. Please enter 'e' for encrypt, 'd' for decrypt, or 'q' to quit.")
            continue

        message = input("Enter your message: ")
        try:
            shift = int(input("Enter the shift value (a number): "))
        except ValueError:
            print("Invalid shift value. Please enter a number.")
            continue

        if mode == 'e':
            result = encrypt(message, shift)
            print(f"Encrypted message: {result}")
        elif mode == 'd':
            result = decrypt(message, shift)
            print(f"Decrypted message: {result}")

if __name__ == "__main__":
    main()