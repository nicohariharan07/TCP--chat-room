# tcp_server.py
import socket
import threading

HOST = "127.0.0.1"  # localhost
PORT = 5555

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []
nicknames = []

def broadcast(message):
    """Send message to all connected clients"""
    for client in clients:
        client.send(message)

def handle_client(client):
    """Handle messages from a client"""
    while True:
        try:
            msg = client.recv(1024)
            broadcast(msg)
        except:
            index = clients.index(client)
            clients.remove(client)
            client.close()
            nickname = nicknames[index]
            broadcast(f"{nickname} left the chat.".encode())
            nicknames.remove(nickname)
            break

def receive():
    print(f"Server running on {HOST}:{PORT}")
    while True:
        client, address = server.accept()
        print(f"Connected with {address}")

        client.send("NICK".encode())
        nickname = client.recv(1024).decode()
        nicknames.append(nickname)
        clients.append(client)

        print(f"Nickname is {nickname}")
        broadcast(f"{nickname} joined the chat!".encode())
        client.send("Connected to server!".encode())

        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

receive()
