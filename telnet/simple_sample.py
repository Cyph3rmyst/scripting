import getpass
import telnetlib

# initiate target
target = "192.168.56.108"
user = "msfadmin"

# user = input("Enter your username: ")
# passwd = getpass.getpass("Enter your password: ")

# connect to the object
tn = telnetlib.Telnet(target)
passwd = getpass.getpass("Enter password:")

# try authentitaction
tn.read_until(b"login:")

tn.write(user.encode("ascii") + b"\n")

tn.read_until(b"Password:")
tn.write(passwd.encode("ascii") + b"\n")

# try running commands

tn.write(b"whoami")

print(tn.read_all().decode("ascii"))
