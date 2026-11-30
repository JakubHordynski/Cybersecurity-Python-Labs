import string


def password_checker(password):
    special = string.punctuation
    validatorl = []
    for i in password:
        if i.isdigit():
            validatorl.append('D')
        elif i.isupper():
            validatorl.append('U')
        elif i.islower():
            validatorl.append('L')
        elif i in special:
            validatorl.append('S')

    validator = len(set(validatorl))
    if len(password) >= 8:
        validator += 1

    if validator == 1:
        print('Password is weak')
    elif validator == 2:
        print('Password is acceptable')
    elif validator == 3:
        print('Password is advanced')
    elif validator >= 4:
        print('Password is strong')
    else:
        print('Password is tragic')


password = input("Enter Password: ")
password_checker(password)