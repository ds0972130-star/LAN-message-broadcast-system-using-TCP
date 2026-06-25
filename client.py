import socket

server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

server.bind(("0.0.0.0",5000))
server.listen(1)

print("waiting for phone")

conn,addr = server.accept()
print("connected:",addr)

while True:
    message = conn.recv(1024).decode()

    if not message:
        break

    print("phone:",message)

conn.close()    
