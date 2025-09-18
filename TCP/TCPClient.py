from socket import *
# Server connection details
serverName = '127.0.0.1'  # Localhost IP address
serverPort = 12000         # Server port number

# Loop to continuously send messages until 'exit' is entered
while True:
    # Get user input
    sentence = input("Input lowercase sentence (type 'exit' to quit): ")
    
    # Check if user wants to exit
    if sentence.lower() == 'exit':
        print("Exiting client...")
        break
    
    # Create TCP socket for each connection
    clientSocket = socket(AF_INET, SOCK_STREAM)
    
    try:
        # Connect to the server
        clientSocket.connect((serverName, serverPort))
        
        # Send message as bytes
        clientSocket.send(sentence.encode())
        
        # Receive response from server
        modifiedSentence = clientSocket.recv(1024)
        print("From Server:", modifiedSentence.decode())
        
    except Exception as e:
        print(f"Error communicating with server: {e}")
    
    finally:
        # Always close the socket
        clientSocket.close()

print("Client disconnected.")