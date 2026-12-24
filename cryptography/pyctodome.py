from cryptography.fernet import Fernet

# generate key and its cipher_suiter

key = Fernet.generate_key()
cipher = Fernet(key)

# create  a key file
with open("keys.txt","w") as file:
    file.write(str(key))

# read any file and encrypt all its contents

filename = "SUVERY FINDINGS.odp"
with open(filename,"rb") as f:
    contents = f.read()
    # encrypt all the contents
    conti = cipher.encrypt(contents)
    # recreate the file again
    with open(filename,"wb") as new_file:
        new_file.write(conti)