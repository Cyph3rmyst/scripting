# objective: create a cryptography suite and use it to encrypt the file content

# import the cryptography library
from cryptography.fernet import Fernet

# generate a key 

#key = Fernet.generate_key()
# create a cipher_suite
#cipher_suite = Fernet(key)

# and because the key is generated at random ,save the key
with open("key.txt","r") as f:
    key = f.read()
    cipher_suite = Fernet(key)

# now open the file you want to encrypt 

filename = "file.txt"

# decrypt the file finally
with open(filename,"r") as file:
    content = file.read()
    with open(filename,"w") as f:
        # perform decryption
       decry = cipher_suite.decrypt(content)
       f.write(decry.decode())
       #print(decry)
    