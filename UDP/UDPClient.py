# Import socket module for network communication
import socket 

# Define server address and port
serverName = '127.0.0.1'  # Localhost IP address
serverPort = 12000        # Port number to connect to

# Create a UDP socket
# AF_INET: IPv4 address family
# SOCK_DGRAM: UDP socket type (connectionless)
clientSocket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

try:
    # Continuously prompt user for input until they type "exit"
    while True:
        # Get user input
        message = input('Input lowercase sentence (type "exit" to quit): ')
        
        # Check if user wants to exit
        if message.lower() == 'exit':
            break
            
        # Send the message to the server
        # encode(): Convert string to bytes before sending
        # (serverName, serverPort): Destination address tuple
        clientSocket.sendto(message.encode(), (serverName, serverPort))
        
        # Receive response from the server
        # 2048: Maximum buffer size for incoming data (in bytes)
        # recvfrom() returns both the data and the address of the sender
        modifiedMessage, serverAddress = clientSocket.recvfrom(2048)
        
        # Print the server's response after decoding bytes back to string
        print(modifiedMessage.decode())
      
        
        # Print the server's address information
        print(serverAddress)
finally:
    # Ensure socket is closed even if an error occurs
    clientSocket.close()
    print("Connection closed.")