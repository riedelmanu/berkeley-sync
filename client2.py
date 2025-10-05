import socket
import datetime
import pickle
import random

HOST = '127.0.0.1'
PORT = 5000

def main():
    client_socket = socket.socket()
    client_socket.connect((HOST, PORT))

    local_time = datetime.datetime.now() + datetime.timedelta(seconds=random.randint(-5, 5))
    print(f" Hora local inicial: {local_time}")
    client_socket.send(pickle.dumps(local_time))

    adjustment = pickle.loads(client_socket.recv(1024))
    local_time += datetime.timedelta(seconds=adjustment)
    print(f"⏰ Hora ajustada: {local_time}")

    client_socket.close()

if __name__ == '__main__':
    main()
