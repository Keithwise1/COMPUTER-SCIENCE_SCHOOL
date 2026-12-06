import socket

# Create a TCP/IP socket
s = socket.socket()

# Connect to the server running on localhost at port 12345
s.connect(('localhost', 12345))

# Send a message to the server
s.send('Hello from client'.encode())

# Receive the server's response (up to 1024 bytes)
data = s.recv(1024)
print('Received:', data.decode())

# Close the connection
s.close()