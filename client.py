import socket
import threading
import sys
import os

HOST = '127.0.0.1'
PORT = 5050

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

name = input("Enter your name: ")
client.send(f"{name} has joined the chat!".encode())

running = True

def receive():
    global running
    try:
        while running:
            msg = client.recv(1024).decode()
            if not msg:
                break

            if not msg.startswith(f"{name}:"):
                print(f"\r{msg}\nYou: ", end="") 
    except:
        pass
    finally:
        running = False
        client.close()
        print("\nDisconnected from server.")

def send():
    global running
    try:
        while running:
            msg = input("You: ") 
            if msg.lower() in ["exit", "quit"]:
                try:
                    client.send(f"{name} has left the chat.".encode())
                except:
                    pass
                running = False
                client.close()
                print("You have left the chat.")
                os._exit(0)
            elif msg.strip():
                client.send(f"{name}: {msg}".encode())
    except (EOFError, KeyboardInterrupt):
        try:
            client.send(f"{name} has left the chat.".encode())
        except:
            pass
        client.close()
        print("You have left the chat.")
        os._exit(0)

threading.Thread(target=receive, daemon=True).start()
send()
