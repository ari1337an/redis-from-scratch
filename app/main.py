import socket  # noqa: F401
import threading
from app.resp import resp_parser, resp_encode
import time 
from collections import defaultdict

database: dict[bytes, tuple[bytes, float | None]] = {}
listdb = defaultdict(list)

def none_resp():
    return b"$-1\r\n"

def ok_resp():
    return b'+OK\r\n'

def int_resp(val: int):
    return b":"+str(val).encode()+b"\r\n"

def execute_command(buffer: list[bytes]):
    command = buffer[0].decode().upper()
    if command == "PING":
        return b"+PONG\r\n"
    elif command == "ECHO":
        return resp_encode(buffer[1])
    elif command == "SET":
        option = None 
        duration = None
        if len(buffer) == 5 and (buffer[3] == b'EX' or buffer[3] == b'PX'):
            option = buffer[3]
            duration = int(buffer[4])
            print(option, duration)
        handle_set(buffer[1], buffer[2], option, duration)
        return ok_resp()
    elif command == "GET":
        if (res := handle_get(buffer[1])) is None:
            return none_resp()
        return resp_encode(res)
    elif command == "RPUSH":
        for i in range(2,len(buffer)):
            listdb[buffer[1]].append(buffer[i])
        return int_resp(len(listdb[buffer[1]]))
    else:
        return b"+UNKNOWN\r\n"

def handle_set(key: bytes, value: bytes, option: bytes | None = None, duration: int|None = None):
    expiry:float|None = None
    if option == b'EX':
        if duration is None:
            raise ValueError("Duration is required for EX operation.")
        expiry = time.monotonic() + duration
    elif option == b'PX':
        if duration is None:
            raise ValueError("Duration is required for EX operation.")
        expiry = time.monotonic() + duration/1000

    print(expiry)
    database[key] = (value, expiry)

def handle_get(key: bytes):
    ent = database.get(key)
    if ent is None:
        return None
    
    value, ex = ent
    if ex != None and time.monotonic() >= ex:
        del database[key]
        return None
    
    return value

def addressing(address):
    return "["+str(address[0])+":"+str(address[1])+"] "

def handle_client(connection, address):
    print("Client connected: ", address[0], ":", address[1])

    buffer = bytearray()

    with connection:
        while True:
            print(addressing(address), "Waiting for command...")
            data = connection.recv(1024)
            print(addressing(address), resp_parser(data))

            if not data:
                print(addressing(address), "Client disconnected")
                break

            buffer.extend(data)

            # Process all complete commands
            while True:
                ent = resp_parser(buffer)
                if ent is None:
                    break # incomplete command, wait for more data

                buf, n = ent 

                # remove consumed bytes 
                del buffer[:n]

                # execute 
                response = execute_command(buf)

                # respond
                connection.send(response)
            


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