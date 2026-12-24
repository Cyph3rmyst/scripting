# i dont know why this code isnt working ? But i realize the code is okay
import socket

# create the target
target = "127.0.0.1"
port = 4444

# create socket object
udp_client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# just send,no needto connect udp is connectionless protocol

# send data via udp
udp_client.sendto(b"GET / HTTP/1.1\r\nHost:127.0.0.1\r\n\r\n", (target, port))

# receive some data
data, addr = udp_client.recvfrom(4096)

print(data.decode())

udp_client.close()
