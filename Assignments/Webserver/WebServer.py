#!/usr/bin/env python3

import socket
import os

import json
import urllib.parse
from datetime import datetime

def save_user_data(name, age):
    """Save user data to JSON file"""
    data_file = "users.json"
    
    # Create new user entry
    user_entry = {
        "name": name,
        "age": int(age),
        "timestamp": datetime.now().isoformat()
    }
    
    # Load existing data or create new list
    if os.path.exists(data_file):
        try:
            with open(data_file, 'r') as f:
                users = json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            users = []
    else:
        users = []
    
    # Add new user
    users.append(user_entry)
    
    # Save back to file
    with open(data_file, 'w') as f:
        json.dump(users, f, indent=2)
    
    return len(users)

def parse_form_data(form_data):
    """Parse URL-encoded form data"""
    parsed_data = {}
    pairs = form_data.split('&')
    for pair in pairs:
        if '=' in pair:
            key, value = pair.split('=', 1)
            key = urllib.parse.unquote_plus(key)
            value = urllib.parse.unquote_plus(value)
            parsed_data[key] = value
    return parsed_data

def main():
    # Server configuration
    server_host = '127.0.0.1'  # localhost
    server_port = 8080         # Using port 8080 instead of 80
    
    # Create a TCP socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Allow socket to be reused immediately after program ends
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        # Bind the socket to the server address and port
        server_socket.bind((server_host, server_port))
        
        # Listen for incoming connections (max 1 in queue)
        server_socket.listen(5)
        
        print(f"Server running on http://{server_host}:{server_port}")
        print("Waiting for a connection...")
        
        while True:
            # (i) Accept a connection from a client
            connection_socket, client_address = server_socket.accept()
            print(f"Connection from {client_address}")
            
            try:
                # (ii) Receive HTTP request from the connection
                request = connection_socket.recv(1024).decode('utf-8')
                print(f"Received request:\n{request}")
                
                if not request:
                    connection_socket.close()
                    continue
                
                # (iii) Parse the request to determine the specific file being requested
                request_lines = request.split('\n')
                first_line = request_lines[0]
                
                # Extract method, filename, and HTTP version
                # Expected format: "GET /filename.html HTTP/1.1" or "POST /submit HTTP/1.1"
                method, path, http_version = first_line.split()
               
                
                print(f"Method: {method}, Path: {path} ,HTTP.V {http_version}")
                
                # Handle POST requests for form submission
                if method == "POST" and path == "/submit":
                    # Find the content length
                    content_length = 0
                    for line in request_lines:
                        if line.lower().startswith('content-length:'):
                            content_length = int(line.split(':')[1].strip())
                            break
                    
                    # Find the form data (after the empty line)
                    form_data = ""
                    empty_line_found = False
                    for line in request_lines:
                        if empty_line_found:
                            form_data += line
                        elif line.strip() == "":
                            empty_line_found = True
                    
                    # Parse form data
                    parsed_data = parse_form_data(form_data.strip())
                    
                    if 'name' in parsed_data and 'age' in parsed_data:
                        # Save user data to JSON
                        user_count = save_user_data(parsed_data['name'], parsed_data['age'])
                        
                        # Create success response
                        success_html = f"""
                        <!DOCTYPE html>
                        <html>
                        <head>
                            <title>Registration Success</title>
                            <style>
                                body {{ font-family: Arial, sans-serif; max-width: 600px; margin: 50px auto; padding: 20px; }}
                                .container {{ background-color: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
                                .success {{ color: #27ae60; font-weight: bold; }}
                                .info {{ background-color: #f8f9fa; padding: 15px; border-radius: 5px; margin: 15px 0; }}
                            </style>
                        </head>
                        <body>
                            <div class="container">
                                <h1 class="success">Registration Successful!</h1>
                                <div class="info">
                                    <p><strong>Name:</strong> {parsed_data['name']}</p>
                                    <p><strong>Age:</strong> {parsed_data['age']}</p>
                                    <p><strong>Total Users Registered:</strong> {user_count}</p>
                                </div>
                                <p><a href="/">Back to Home</a></p>
                            </div>
                        </body>
                        </html>
                        """
                        
                        response_headers = "HTTP/1.1 200 OK\r\n"
                        response_headers += "Content-Type: text/html\r\n"
                        response_headers += f"Content-Length: {len(success_html)}\r\n"
                        response_headers += "Connection: close\r\n"
                        response_headers += "\r\n"
                        
                        response = response_headers + success_html
                        connection_socket.send(response.encode('utf-8'))
                        
                        print(f"User registered: {parsed_data['name']}, Age: {parsed_data['age']}")
                    else:
                        # Invalid form data
                        error_html = """
                        <!DOCTYPE html>
                        <html>
                        <body>
                            <h1>Error</h1>
                            <p>Invalid form data received.</p>
                            <p><a href="/">Back to Home</a></p>
                        </body>
                        </html>
                        """
                        
                        response_headers = "HTTP/1.1 400 Bad Request\r\n"
                        response_headers += "Content-Type: text/html\r\n"
                        response_headers += f"Content-Length: {len(error_html)}\r\n"
                        response_headers += "Connection: close\r\n"
                        response_headers += "\r\n"
                        
                        response = response_headers + error_html
                        connection_socket.send(response.encode('utf-8'))
                
                # Handle GET requests for files
                elif method == "GET":
                    # If path is just "/", serve index.html
                    if path == "/":
                        filename = "index.html"
                    else:
                        # Remove leading slash from path
                        filename = path[1:]
                
                    print(f"Requested file: {filename}")
                
                    # (iv) Get the requested file from the server's file system
                    try:
                        with open(filename, 'rb') as file:
                            file_content = file.read()
                    
                        # (v) Create HTTP response message with header lines
                        # Determine content type based on file extension
                        if filename.endswith('.html'):
                            content_type = 'text/html'
                        elif filename.endswith('.css'):
                            content_type = 'text/css'
                        elif filename.endswith('.js'):
                            content_type = 'application/javascript'
                        elif filename.endswith('.jpg') or filename.endswith('.jpeg'):
                            content_type = 'image/jpeg'
                        elif filename.endswith('.png'):
                            content_type = 'image/png'
                        else:
                            content_type = 'text/plain'
                    
                        # Create HTTP response headers
                        response_headers = f"HTTP/1.1 200 OK\r\n"
                        response_headers += f"Content-Type: {content_type}\r\n"
                        response_headers += f"Content-Length: {len(file_content)}\r\n"
                        response_headers += f"Connection: close\r\n"
                        response_headers += f"\r\n"  # Empty line separates headers from body
                    
                        # (vi) Send the response over the TCP connection
                        connection_socket.send(response_headers.encode('utf-8'))
                        connection_socket.send(file_content)
                    
                        print(f"Sent file: {filename}")
                
                    except FileNotFoundError:
                        # Return 404 Not Found error message
                        error_message = "<html><body><h1>404 Not Found</h1><p>The requested file was not found on this server.</p></body></html>"
                    
                        response_headers = "HTTP/1.1 404 Not Found\r\n"
                        response_headers += "Content-Type: text/html\r\n"
                        response_headers += f"Content-Length: {len(error_message)}\r\n"
                        response_headers += "Connection: close\r\n"
                        response_headers += "\r\n"
                    
                        response = response_headers + error_message
                        connection_socket.send(response.encode('utf-8'))
                    
                        print(f"File not found: {filename}")
                
                else:
                    # Method not supported
                    error_html = """
                    <!DOCTYPE html>
                    <html>
                    <body>
                        <h1>405 Method Not Allowed</h1>
                        <p>This server only supports GET and POST methods.</p>
                    </body>
                    </html>
                    """
                    
                    response_headers = "HTTP/1.1 405 Method Not Allowed\r\n"
                    response_headers += "Content-Type: text/html\r\n"
                    response_headers += f"Content-Length: {len(error_html)}\r\n"
                    response_headers += "Connection: close\r\n"
                    response_headers += "\r\n"
                    
                    response = response_headers + error_html
                    connection_socket.send(response.encode('utf-8'))
                
            except Exception as e:
                print(f"Error processing request: {e}")
            
            finally:
                # Close the connection socket
                connection_socket.close()
                print("Connection closed\n")
    
    except KeyboardInterrupt:
        print("\nServer shutting down...")
    except Exception as e:
        print(f"Server error: {e}")
    finally:
        server_socket.close()

if __name__ == "__main__":
    main()