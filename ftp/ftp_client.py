import ftplib

# connection details

hostname = "192.168.56.103"
username = "msfadmin"
password = "msfadmin"

# connect to server

ftp_server = ftplib.FTP(hostname,username,password)

# list directories

dir = ftp_server.dir()

current_dir = ftp_server.cwd("/")

print(current_dir)

new_dir = ftp_server.dir()
