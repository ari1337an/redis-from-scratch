import socket 
from app.commands.execute import execute_command
from app.resp import resp_parser
from app.literals import addressing

def handle_client(connection: socket.socket, address: socket._RetAddress):
    print("Client connected: ", address[0], ":", address[1])

    buffer = bytearray()

    with connection:
        while True:
            print(addressing(address), "Waiting for command...")
            data = connection.recv(1024)
            print(addressing(address), resp_parser(bytearray(data)))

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