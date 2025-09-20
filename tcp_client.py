# tcp_client.py
import socket
import threading

nickname = input("Enter your nickname: ")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 5555))

def receive():
    while True:
        try:
            msg = client.recv(1024).decode()
            if msg == "NICK":
                client.send(nickname.encode())
            else:
                print(msg)
        except:
            print("Disconnected from server.")
            client.close()
            break

def write():
    while True:
        msg = f"{nickname}: {input('')}"
        client.send(msg.encode())

threading.Thread(target=receive).start()
threading.Thread(target=write).start()
