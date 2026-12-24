# upload file to ftp server

import ftplib

# enter the required info

hostname = "192.168.56.103"
username = "anonymous"
password = "anonymous"
# password is msfadmin
ftp_server = ftplib.FTP(hostname, username, password)


ftp_server.encoding = "utf-8"

filename = "access.log"

with open(filename, "rb") as file:
    ftp_server.storbinary(f"STOR {filename}", file)


# list the directory files in the server
dirs = ftp_server.dir()


# terminate the connection
ftp_server.quit()
