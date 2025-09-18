from socket import *
# Set the server port number
serverPort = 12000
# Create TCP socket
serverSocket = socket(AF_INET, SOCK_STREAM)
# Bind the socket to the port
serverSocket.bind(('', serverPort))
# Listen for incoming connections (max 1 in queue)
serverSocket.listen(1)
print("The server is ready to receive")
# Run the server loop
while True:
    # Accept a connection from a client
    connectionSocket, addr = serverSocket.accept()
    # Receive message from client
    sentence = connectionSocket.recv(1024)
    # Decode the message and check if it's 'exit'
    message = sentence.decode().strip()
    if message.lower() == 'exit':
        print('Exit command received. Shutting down server.')
        connectionSocket.close()
        break
    # Convert message to uppercase
    capitalizedSentence = sentence.upper()
    # Send the capitalized message back to client
    connectionSocket.send(capitalizedSentence)
    print(f'Connection from {addr}, message: {message}')
    # Close the connection
    connectionSocket.close()
# Close the server socket
serverSocket.close()