from math import log2
import string

password = input("Enter your password: ")

def grading(Entropy):
    if Entropy < 28:
        return "Very weak"
    elif Entropy >= 28 and Entropy < 36:
        return "Weak"
    elif Entropy >= 36 and Entropy < 60:
        return "Moderate"
    elif Entropy >= 60 and Entropy < 128:
        return "Strong"
    elif Entropy >= 128:
        return "Very strong"


def password_entropy(password):
    Indicator = {"Small character": 0,"Big character": 0,"Digits": 0,"Special character": 0}
    length = len(password)
    Sum = 0
    for character in password:
        if character.isdigit():
            if Indicator["Digits"] == 0:
                Sum += 10
            Indicator["Digits"] += 1
        if character.islower():
            if Indicator["Small character"] == 0:
                Sum += 26
            Indicator["Small character"] += 1
        if character.isupper():
            if Indicator["Big character"] == 0:
                Sum += 26
            Indicator["Big character"] += 1
        if character in string.punctuation:
            if Indicator["Special character"] == 0:
                Sum += 32
            Indicator["Special character"] += 1

    Entropy = round(length * log2(Sum), 2)

    print("Sum: " + str(Sum))
    print("Length: " + str(length))
    for key, value in Indicator.items():
        print(key + ": " + str(value))
    print("Entropy: " + str(Entropy) + " bits")
    print("Grade: ", grading(Entropy))

password_entropy(password)

