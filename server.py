import socket
import threading

HOST = '127.0.0.1'
PORT = 5050

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []

def handle_client(client, addr):
    while True:
        try:
            msg = client.recv(1024).decode()
            if not msg:
                break
            broadcast(msg, client)
        except:
            break
    if client in clients:
        print(f"Disconnected: {addr}")
        clients.remove(client)
    client.close()

def broadcast(msg, sender=None):
    for client in clients:
        if client != sender:
            try:
                client.send(msg.encode())
            except:
                client.close()
                if client in clients:
                    clients.remove(client)

print(f"Server running on {HOST}:{PORT}")

while True:
    client, addr = server.accept()
    print(f"Connected: {addr}")
    clients.append(client)
    threading.Thread(target=handle_client, args=(client, addr), daemon=True).start()
