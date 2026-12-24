"""
- import os and cryptography library
- generate clean key
- find files in the directory
- open each file at a time and encrypt it
- 
"""

import os
from cryptography.fernet import Fernet


key = Fernet.generate_key()
cipher_suite =Fernet(key)

# create the key file
with open("key.txt","w") as key_file:
    key_file.write(str(key.decode()))

# find the files in "filesdir"

dir = os.chdir("files")
files = os.listdir()

for file in files:
    with open(file,"r") as txt:
        content = txt.read()
        print(content)