def encrypt(ToEncrypt, key):
    Encrypted = ""
    for i in ToEncrypt.upper():
        if i.isalpha():
           Encrypted += chr((ord(i.upper()) - 65 + key)% 26 + 65)
        else:
            Encrypted += i
    print(Encrypted)

def decrypt(ToDecrypt, key):
    Decrypted = ""
    for i in ToDecrypt.upper():
        if i.isalpha():
            Decrypted += chr((ord(i.upper()) - key - 65)% 26 + 65)
        else:
            Decrypted += i
    print(Decrypted)


Option = input("Decrypt or Encrypt?: ")

if Option == "Encrypt":
    ToEncrypt = input("What would you like to encrypt?: ")
    key = int(input("KEY: "))
    encrypt(ToEncrypt, key)
if Option == "Decrypt":
    ToDecrypt = input("What would you like to decrypt?: ")
    key = int(input("KEY: "))
    decrypt(ToDecrypt, key)








