from cryptography.fernet import Fernet

# read key and create a corresponding cipher
with open("keys.txt","r") as file:
    key = file.read()
    cipher = Fernet(key)

    # open the file to decrypt
    filename = "SUVERY FINDINGS.odp"
    with open(filename,"rb") as f:
        contents = f.read()
        with open(filename,"wb") as new_file:
            conti = cipher.decrypt(key)
            new_file.write(conti.decode())
