import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("10.193.240.247",5000))

while True:
     msg = input("Message: ")
     client.send(msg.encode())
