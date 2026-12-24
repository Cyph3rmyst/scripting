# useful for fuzzing.test services

# it actually returns alot of data such as Server,Content-type,Etag,could retrieve alot of http headers

import socket

# create the target
target = "127.0.0.1"
port = 4444

# create the socket object
tcp_client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# AF_INET -- means ipV4
# SOCK_STREAM -- means tcp

# connect to the target
tcp_client.connect((target, port))

# send some data to the server
# tcp_client.send(b"GET / HTTP/1.1\r\nHost:192.168.56.103\r\n\r\n")


tcp_client.send(b"AAABBBCCC")

# data has to be sent in bytes,the SOP for TCP/IP

# receive data from server 4096
resp = tcp_client.recv(4096)


print(f"[*] Received: {resp.decode()}")
