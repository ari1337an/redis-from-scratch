from app.commands.llen import command_handle_llen
from app.commands.lpop import command_handle_lpop
from app.commands.ping import command_handle_ping
from app.commands.echo import command_handle_echo
from app.commands.set import command_handle_set
from app.commands.get import command_handle_get
from app.commands.rpush import command_handle_rpush
from app.commands.lrange import command_handle_lrange
from app.commands.lpush import command_handle_lpush
from app.commands.blpop import command_handle_blpop
from app.data.inmemorydatabase import InMemoryDatabase

database = InMemoryDatabase.keyvaluestore
listdb = InMemoryDatabase.listdb

def execute_command(buffer: list[bytes]):
    command = buffer[0].decode().upper()
    if command == "PING":
        return command_handle_ping()
    elif command == "ECHO":
        return command_handle_echo(buffer[1:])
    elif command == "SET":
        return command_handle_set(buffer[1:])
    elif command == "GET":
        return command_handle_get(buffer[1:])
    elif command == "RPUSH":
        return command_handle_rpush(buffer[1:])
    elif command == "LRANGE":
        return command_handle_lrange(buffer[1:])
    elif command == "LPUSH":
        return command_handle_lpush(buffer[1:])
    elif command == "LLEN":
        return command_handle_llen(buffer[1:])
    elif command == "LPOP":
        return command_handle_lpop(buffer[1:])
    elif command == "BLPOP":
        return command_handle_blpop(buffer[1:])
    else:
        return b"+UNKNOWN\r\n"