import socket
import datetime
import pickle

HOST = '127.0.0.1'
PORT = 5000

def get_time_difference(client_time, server_time):
    diff = (client_time - server_time).total_seconds()
    return diff

def main():
    server_socket = socket.socket()
    server_socket.bind((HOST, PORT))
    server_socket.listen(2)

    print(" Coordinador esperando clientes...")
    clients = []
    times = []

    for i in range(2):
        conn, addr = server_socket.accept()
        print(f"Cliente conectado desde {addr}")
        clients.append(conn)

    server_time = datetime.datetime.now()
    times.append(server_time)
    print(f"Hora del coordinador: {server_time}")

    for conn in clients:
        client_time = pickle.loads(conn.recv(1024))
        times.append(client_time)
        print(f"Hora recibida: {client_time}")

    diffs = [get_time_difference(t, server_time) for t in times]
    avg_diff = sum(diffs) / len(diffs)
    print(f"Diferencia promedio: {avg_diff:.2f} segundos")

    for conn, t in zip(clients, times[1:]):
        adjustment = avg_diff - get_time_difference(t, server_time)
        conn.send(pickle.dumps(adjustment))
        print(f"Enviado ajuste {adjustment:.2f}s")

    print(" Sincronización completada.")
    server_socket.close()

if __name__ == '__main__':
    main()
