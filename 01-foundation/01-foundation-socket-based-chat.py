#A socket is an endpoint for communication between two machines
#Two apps exchange data through sockets

#Server:
import socket

server = socket.socket()
server.bind(("localhost", 9999))
server.listen(1)

print("Waiting fo connection...")

conn, addr = server.accept()
print("Connected: ", addr)

while True:
    msg = conn.recv(1024).decode()
    if not msg:
        break
    print("Clint: ", msg)
    conn.send(("Server received: "+msg).encode())
conn.close()


#Client
import socket

client = socket.socket()
client.connect(("localhost", 9999))

while True:
    msg = input("You: ")
    client.send(msg.encode())
    
    response = client.recv(1024).decode()
    print(response)
    
#These should be on different files server.py, client.py
#use python server.py, python client.py 