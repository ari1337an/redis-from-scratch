import time

from app.literals import none_resp
from app.resp import resp_encode
from app.data.inmemorydatabase import InMemoryDatabase

database = InMemoryDatabase.keyvaluestore
listdb = InMemoryDatabase.listdb

def command_handle_get(buffer: list[bytes]):
    if (res := handle_get(buffer[0])) is None:
        return none_resp()
    return resp_encode(res)

def handle_get(key: bytes):
    ent = database.get(key)
    if ent is None:
        return None
    
    value, ex = ent
    if ex != None and time.monotonic() >= ex:
        del database[key]
        return None
    
    return value