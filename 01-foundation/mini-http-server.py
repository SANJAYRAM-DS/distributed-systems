import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 8080))
server.listen(5)

print("HTTP server running on port 8080...")

while True:
    client_socket, addr = server.accept()

    request = client_socket.recv(1024).decode()
    print("Request:")
    print(request)

    response = (
        "HTTP/1.1 200 OK\r\n"
        "Content-Type: text/html\r\n"
        "\r\n"
        "<h1>Hello from Mini HTTP Server!</h1>"
    )

    client_socket.send(response.encode())
    client_socket.close()