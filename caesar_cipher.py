def caesar_cipher(text, shift, mode='encrypt'):
    result = ""
    if mode == 'decrypt':
        shift = -shift

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result



if __name__ == "__main__":
    text = input("Enter text: ")
    shift = int(input("Enter shift value: "))
    
    encrypted = caesar_cipher(text, shift, mode='encrypt')
    decrypted = caesar_cipher(encrypted, shift, mode='decrypt')

    print(f"\nEncrypted: {encrypted}")
    print(f"Decrypted: {decrypted}")
