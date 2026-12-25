import socket
import threading

from app.handle_client import handle_client

def main():
    print("Starting socket server at localhost:6379")
    server_socket = socket.create_server(("localhost", 6379), reuse_port=True)
    
    while True:
        print("Waiting for client...")
        connection, address = server_socket.accept() # wait for client

        thread = threading.Thread(
             target=handle_client,
             args=(connection, address),
             daemon=True
        )

        thread.start()


if __name__ == "__main__":
    main()