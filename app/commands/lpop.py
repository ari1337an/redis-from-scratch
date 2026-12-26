from app.data.inmemorydatabase import InMemoryDatabase
from app.resp import resp_encode, resp_encode_arr

database = InMemoryDatabase.keyvaluestore
listdb = InMemoryDatabase.listdb
listdb_waiting_queue = InMemoryDatabase.listdb_waiting_queue
listdb_lock = InMemoryDatabase.listdb_lock

def command_handle_lpop(buffer: list[bytes]):
    times = int(buffer[1].decode()) if len(buffer) > 1 else 1
    result = []
    keyname = buffer[0]

    with listdb_lock:
        for i in range(times):
            if len(listdb[keyname]) == 0: 
                break
            result.append(listdb[keyname].popleft())

        ret = None
        if len(buffer) > 1:    
            ret = resp_encode_arr(result) 
        else:
            ret = resp_encode(result[0])
            

        return ret

