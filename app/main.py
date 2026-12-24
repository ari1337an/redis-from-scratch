import socket  # noqa: F401
import threading
from app.resp import resp_parser, resp_encode
import time 

database: dict[bytes, tuple[bytes, float | None]] = {}

def handle_set(key: bytes, value: bytes, option: bytes = None, duration: int = None):
    expiry = None
    if option == b'EX':
        expiry = time.time() + float(duration)
    elif option == b'PX':
        expiry = time.time() + float(duration)/1000

    print(expiry)
    database[key] = (value, expiry)

def handle_get(key: bytes):
    value, ex = database.get(key)
    if ex != None and time.time() > ex:
        return None
    
    return value

def addressing(address):
    return "["+str(address[0])+":"+str(address[1])+"] "

def handle_client(connection, address):
    print("Client connected: ", address[0], ":", address[1])

    with connection:
        while True:
            print(addressing(address), "Waiting for command...")
            data = connection.recv(1024)
            print(addressing(address), resp_parser(data))

            if not data:
                print(addressing(address), "Client disconnected")
                break

            # Process commands
            buf, n = resp_parser(data)
            command = buf[0].decode().upper()
            if command == "PING":
                connection.send(b"+PONG\r\n")
            elif command == "ECHO":
                connection.send(resp_encode(buf[1]))
            elif command == "SET":
                option = None 
                duration = None
                if len(buf) == 5 and (buf[3] == b'EX' or buf[3] == b'PX'):
                    option = buf[3]
                    duration = float(buf[4].decode())
                    print(option, duration)
                handle_set(buf[1], buf[2], option, duration)
                connection.send(b'+OK\r\n')
            elif command == "GET":
                message = handle_get(buf[1])
                connection.send(resp_encode(message))
            else:
                connection.send(b"+UNKNOWN\r\n")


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