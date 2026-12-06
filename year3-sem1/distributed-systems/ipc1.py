import socket

# Create a TCP/IP socket
s = socket.socket()

# Bind the socket to a specific host and port
s.bind(('localhost', 12345))

# Listen for incoming connections (max 1 connection waiting in queue)
s.listen(1)
print('Server listening...')

# Accept a connection from a client
conn, addr = s.accept()
print('Connected by', addr)

# Receive up to 1024 bytes of data from the client
data = conn.recv(1024)
print('Received:', data.decode())

# Send a response back to the client
conn.send("Hello from server".encode())

# Close the connection
conn.close()