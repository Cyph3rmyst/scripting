# objective: create a cryptography suite and use it to encrypt the file content
# goal: use the os library to find files in the current dir as encrypt them

# import the cryptography library
from cryptography.fernet import Fernet

# generate a key

key = Fernet.generate_key()
# create a cipher_suite
cipher_suite = Fernet(key)

# and because the key is generated at random ,save the key
with open("key.txt", "w") as f:
    f.write(str(key.decode()))

# now open the file you want to encrypt

filename = "file.txt"
with open(filename, "r") as file:
    contents = file.read()
    with open(filename, "w") as new_f:
        # encrypt the contents
        cont = contents.encode()
        encry = cipher_suite.encrypt(cont)
        new_f.write(encry.decode())
