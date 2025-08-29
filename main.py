import string

Encrypt = input("Enter The Encryption key: ")

letters = list(string.ascii_lowercase + string.ascii_uppercase + string.digits + " " + string.punctuation)


def encode(code):
    new_code = []
    for i in code:
        ind = letters.index(i)
        new_code.append(letters[(ind+int(Encrypt))%len(letters)])

    return "".join(new_code)

def decode(code):
    new_code = []
    for i in code:
        ind = letters.index(i)
        new_code.append(letters[(ind-int(Encrypt))%len(letters)])

    return "".join(new_code)

choose = int(input("Choose '1' for encode or '2' for decode: "))
code = input("Enter the encrypted code: ")

if choose == 1:
    print(encode(code))
elif choose == 2:
    print(decode(code))
else:
    print("Enter '1' or '2' !?")

