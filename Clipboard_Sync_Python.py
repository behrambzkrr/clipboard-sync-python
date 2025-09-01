import socket
import threading

HOST = '0.0.0.0'  # Listen on all interfaces
PORT = 5000

clients = []

def handle_client(conn, addr):
    print(f"Connected: {addr}")
    while True:
        try:
            data = conn.recv(1024)
            if not data:
                break
            print(f"Received from {addr}: {data.decode()}")
            # Broadcast to all clients
            for c in clients:
                if c != conn:
                    c.sendall(data)
        except:
            break
    clients.remove(conn)
    conn.close()
    print(f"Disconnected: {addr}")

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    print(f"Clipboard Sync Server listening on {HOST}:{PORT}")

    while True:
        conn, addr = server.accept()
        clients.append(conn)
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

if __name__ == "__main__":
    main()
