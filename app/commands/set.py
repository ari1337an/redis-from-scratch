import time

from app.data.inmemorydatabase import InMemoryDatabase
from app.literals import ok_resp

database = InMemoryDatabase.keyvaluestore
listdb = InMemoryDatabase.listdb

def command_handle_set(buffer: list[bytes]):
    option = None 
    duration = None
    if len(buffer) == 4 and (buffer[2] == b'EX' or buffer[2] == b'PX'):
        option = buffer[2]
        duration = int(buffer[3])
        print(option, duration)
    handle_set(buffer[0], buffer[1], option, duration)
    return ok_resp()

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