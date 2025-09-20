# 🗨 TCP Chat Room (Client-Server Model)

## 📌 Overview
This project is a *TCP-based Chat Room* built using Python sockets.  
It follows the *Client-Server architecture* where:
- The *server* handles incoming connections and broadcasts messages.
- Multiple *clients* can connect, send, and receive messages in real time.


## ⚙ Features
- Multi-client chat support  
- Real-time message broadcasting  
- Simple nickname system  
- Disconnection handling  


## 🛠 Tech Stack
- *Language:* Python 3  
- *Libraries:* socket, threading  
- *Protocol:* TCP  



## 📂 Project Structure

chat-room/ │── tcp_server.py   # Server code │── tcp_client.py   # Client code


## ▶ How to Run

### 1️⃣ Start the Server
Run the server to listen for incoming connections:
```bash
python tcp_server.py

Expected output:

Server running on 127.0.0.1:5555
Connected with ('127.0.0.1', 64397)
Nickname is hari
Connected with ('127.0.0.1', 64402)
Nickname is subu

2️⃣ Start Clients

Open a new terminal for each client and run:

python tcp_client.py

Enter a nickname when prompted:

Enter your nickname: subu
subu joined the chat!
Connected to server!

📷 Example Run

Client 1 (hari):

hari: thala epo offline meeting?

Client 2 (subu):

subu: theriyala bro


📚 Learning Outcomes

Hands-on with socket programming

Using TCP for reliable communication

Handling multiple clients with threading


🚀 Future Enhancements

GUI for better chat experience

Private messaging

User authentication

Message history

👨‍💻 Developed with ❤ in Python
