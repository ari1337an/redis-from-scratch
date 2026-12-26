from app.data.inmemorydatabase import InMemoryDatabase
from app.resp import resp_encode_arr
from itertools import islice
from collections import deque

database = InMemoryDatabase.keyvaluestore
listdb = InMemoryDatabase.listdb
list_db_lock = InMemoryDatabase.listdb_lock

def command_handle_lrange(buffer: list[bytes]):
    with list_db_lock: 
        key = buffer[0]
        l = int(buffer[1].decode())
        r = int(buffer[2].decode())
        if l >= 0 and r >= 0:
            r += 1
        elif l >= 0 and r <= 0:
            r = len(listdb[key])+r+1
        elif l <= 0 and r <= 0:
            l = len(listdb[key])+l if len(listdb[key])+l >= 0 else 0
            r = len(listdb[key])+r+1 if len(listdb[key])+r+1 >= 0 else 0
        answer = list(deque(islice(listdb[key], l, r)))
        return resp_encode_arr(answer)
