#  download files with ftp

import ftplib

# the details
server = "192.168.56.101"
username = "msfadmin"
password = "msfadmin"
# cred msfadmin

# connect to the server
ftp_server = ftplib.FTP(server, username, password)


# set the encoding
# why do we need encoding?
ftp_server.encoding = "utf-8"

# lets list the directories to see what we have
dirs = ftp_server.dir()

# perform the download

"""filename = [
    "access.log",
    "download.pcapng",
    "test.txt",
    "vulnerable/samba/deps/autoconf2.59_2.59-1_all.deb",
]"""
filename = "pwn/EulwwMsw"

for i in filename:
    with open(i, "wb") as file:
        print(f"[+] Downloaded Files '{i}' ")
        ftp_server.retrbinary(f"RETR {i}", file.write)


# close the ftp connection
ftp_server.quit()
