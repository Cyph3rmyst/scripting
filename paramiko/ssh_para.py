# import the necessary modules

import paramiko

ssh = paramiko.SSHClient()

ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy)

ssh.connect("192.168.56.105", port=22, username="vboxuser", password="admin", timeout=3)

stdin, stdout, stderr = ssh.exec_command("file ./*;rm install.sh")

print(stdout.read().decode())
