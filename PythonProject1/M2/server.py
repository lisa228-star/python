

print("Server started")
from socket import *
server_socket = socket(AF_INET, SOCK_STREAM)
server_socket.bind(("Localhost", 12345))
server_socket.listen(5)
server_socket.setblocking(False)

clients = []
while True:
    try:
        connection, adress = server_socket.accept()
        client_name = connection.recv(1024).decode()

        print(f"Відбулося підключення: Клієнт {client_name} {adress}")

        connection.send("Вітаємо на нашому сервері!".encode())
        connection.setblocking(False)

        for c in clients:
            c[0].send(f"{client_name} - доєднався до сервера".encode())


        clients.append([connection, client_name])
    except BlockingIOError:
        pass
    for client in clients:
        try:
            message = client[0].recv(1024).decode().strip()
            for c in clients:
                if client == c[0]:
                    c[0].send(f"{client[1]}: {message()}".encode)
        except BlockingIOError:
                pass
        except:
                for c in clients:
                    if client != c:
                        c[0].send(f"{client[1]}: - покинув чат")

client[0].close()
clients.remove(client)




command = connection.recv(1024).decode()
if command == "NAME":
    connection.send(f"Клієнт {client_name} {adress}".encode())
elif command == "EXIT":
    connection.send(f"Гарного тобі дня".encode())
    connection.close()
else:
    connection.send(f"Такої команди нема".encode())
