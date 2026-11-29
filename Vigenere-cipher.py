def VigenereEncrypt(ToEncrypt,key):
    encrypted_text = ''
    for i, sign in enumerate(ToEncrypt.upper()):
        if sign.isalpha():
            k = key[i % len(key)]
            encrypted_text += chr((ord(sign) - 65 + ord(k) - 65) % 26 + 65)
        else:
            encrypted_text += sign
    print(encrypted_text)

def VigenereDecrypt(ToDecrypt,key):
    decrypted_text = ''
    for i, sign in enumerate(ToDecrypt.upper()):
        if sign.isalpha():
            k = key[i % len(key)]
            decrypted_text += chr((ord(sign) - ord(k)) % 26 + 65)
        else:
            decrypted_text += sign
    print(decrypted_text)

Option = input("Decrypt or Encrypt?: ")

if Option == "Encrypt":
    ToEncrypt = input("What would you like to encrypt?: ")
    key = input("KEY: ")
    VigenereEncrypt(ToEncrypt, key)
if Option == "Decrypt":
    ToDecrypt = input("What would you like to decrypt?: ")
    key = input("KEY: ")
    VigenereDecrypt(ToDecrypt, key)
