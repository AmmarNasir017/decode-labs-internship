
def encrypt_caesar(plaintext, shift):
    ciphertext = ""
    for char in plaintext:
    
        if char.isupper():
            cipher_char = chr((ord(char) - 65 + shift) % 26 + 65)
            ciphertext += cipher_char
        
        elif char.islower():
          
            cipher_char = chr((ord(char) - 97 + shift) % 26 + 97)
            ciphertext += cipher_char
        else:
         
            ciphertext += char
    return ciphertext

def decrypt_caesar(ciphertext, shift):
    plaintext = ""
    for char in ciphertext:
        if char.isupper():
         
            plain_char = chr((ord(char) - 65 - shift) % 26 + 65)
            plaintext += plain_char
        elif char.islower():
            plain_char = chr((ord(char) - 97 - shift) % 26 + 97)
            plaintext += plain_char
        else:
            plaintext += char
    return plaintext

if __name__ == "__main__":
    print("--- Cryptographic Engine: Caesar Cipher Active ---")
    
    secret_message = "Cybersecurity Analyst 2026!"
    rotation_key = 3
    
    encrypted_result = encrypt_caesar(secret_message, rotation_key)
    
    decrypted_result = decrypt_caesar(encrypted_result, rotation_key)
    
    print(f"Input Plaintext:  {secret_message}")
    print(f"Shift Key applied: +{rotation_key}")
    print(f"Output Ciphertext: {encrypted_result}")
    print(f"Verified Decoding: {decrypted_result}")