# create a simple cryptography script
from cryptography.fernet  import Fernet

# generate a key and cipher suite
key = Fernet.generate_key()
# the key will be generated in binary format so we'll need to decode it

# think of ciphersuite as what we use to encrypt and decrypt message
cipher_suite = Fernet(key)


print(f"Encryption key is:\n {key.decode()} \n\n")

message = "This is a secret don't tell anybody.".encode()
encrypted_msg = cipher_suite.encrypt(message)

print(f"Encrypted message: \n {encrypted_msg.decode()} \n")


# decrypt the message

decrypted = cipher_suite.decrypt(encrypted_msg)
print(f"Decrypted message is:\n { decrypted.decode()}")

