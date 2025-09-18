from socket import *
# Set the server port number
serverPort = 12000
# Create UDP socket
serverSocket = socket(AF_INET, SOCK_DGRAM)
# Bind the socket to the port
serverSocket.bind(('', serverPort))
print('The Server is ready')
# Run the server loop
while True:
	message, clientAddress = serverSocket.recvfrom(2048)
	# If the message is 'quit', break the loop and stop the server
	if message.decode().strip().lower() == 'quit':
		print('Quit command received. Shutting down server.')
		break
	# Convert message to uppercase
	modifiedMessage = message.upper()
	print(f'Received from {clientAddress}: {message.decode()}')
	# Send the modified message back to the client
	serverSocket.sendto(modifiedMessage, clientAddress)