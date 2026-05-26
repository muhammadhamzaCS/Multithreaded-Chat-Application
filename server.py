import threading
import socket

host = 'localhost'  
port = 5555  

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host, port))
server.listen(5)  

print("Server is running and listening...")

clients = []  
names = []  

def clientqueue(message):
    for client in clients:
        try:
            client.send(message)
        except:
            clients.remove(client)

def handling_chat_clients(client):
    while True:
        try:
            message = client.recv(1024)  
                  clientqueue(message)  
        except:
            index = clients.index(client)
            clients.remove(client)
            client.close()
            client_name = names[index]
            clientqueue(f'{client_name} has left the chat room!'.encode('utf-8'))
            names.remove(client_name)
            break

def receive():
    while True:
        client, address = server.accept()  
        print(f"Connection established with {address}")

        
        client.send('Enter your name: '.encode('utf-8'))
        myclient = client.recv(1024).decode('utf-8')

        names.append(myclient)
        clients.append(client)
        print(f"The name of the client is {myclient}")

        clientqueue(f"{myclient} is now connected to the chat.".encode('utf-8'))

        
        client.send('You are now connected to the chat.'.encode('utf-8'))

        thread = threading.Thread(target=handling_chat_clients, args=(client,))
        thread.start()

if __name__ == "__main__":
    receive()
