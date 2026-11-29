def XOREncrypt(ToEncrypt, key):
    encrypted_text = ''
    for i, sign in enumerate(ToEncrypt):
        encrypted_text += chr(ord(sign) ^ ord(key[i % len(key)]))
    print(encrypted_text.encode('utf-8').hex())


def XORDecrypt(ToDecrypt, key):
    raw_text = bytes.fromhex(ToDecrypt).decode('utf-8')
    decrypted_text = ''
    for i, sign in enumerate(raw_text):
        decrypted_text += chr(ord(sign) ^ ord(key[i % len(key)]))
    print(decrypted_text)


Option = input("Decrypt or Encrypt?: ")

if Option == "Encrypt":
    ToEncrypt = input("What would you like to encrypt?: ")
    key = input("KEY: ")
    XOREncrypt(ToEncrypt, key)
if Option == "Decrypt":
    ToDecrypt = input("What would you like to decrypt?: ")
    key = input("KEY: ")
    XORDecrypt(ToDecrypt, key)

