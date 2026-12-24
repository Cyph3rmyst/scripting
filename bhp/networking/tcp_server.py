# lets crank it

import socket  # this module allows use to use networking
import threading  # allows for concurrent connections

IP = "0.0.0.0"  # listen on all interfaces whether its wlan0..
PORT = 4444  # listen on port 4444


# create the main function
def main():
    # create a socket object we are using ipv4 and tcp for this
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((IP, PORT))  # bind your target intefaces to socket
    server.listen(5)  # listen for five devices
    print(f"Listening on {IP} and port {PORT}...")

    # use an infinite loop to make connections
    while True:
        # accept connection from a client and receive the socket info in "client" and the connection info in "address" variable
        client, address = server.accept()
        print(f"[+] Accepted connection from {address[0]}:{address[1]}")
        # lets use concurrency for multiple connection
        client_handler = threading.Thread(target=handle_client, args=(client,))
        client_handler.start()


def handle_client(client_socket):
    with client_socket as sock:
        request = sock.recv(1024)
        print(f"[*] Received : {request.decode("utf-8")}")
        sock.send(b"ACK")


if __name__ == "__main__":
    main()
