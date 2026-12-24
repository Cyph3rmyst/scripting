from telnetlib import Telnet


# set the target object
host = "192.168.56.103"
portftp = 23
username ="msfadmin"
password ="msfadmin"

tn = Telnet(host,portftp)
#tn.read_until(b"(vsFTPd 2.3.4)")
tn.write(username.encode("ascii") + b"\n")
tn.write(password.encode("ascii") + b"\n")

tn.interact()