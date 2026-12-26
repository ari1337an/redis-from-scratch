from app.data.inmemorydatabase import InMemoryDatabase
from app.resp import resp_encode, resp_encode_arr
database = InMemoryDatabase.keyvaluestore
listdb = InMemoryDatabase.listdb

def command_handle_lpop(buffer: list[bytes]):
    times = int(buffer[1].decode()) if len(buffer) > 1 else 1
    result = []
    for i in range(times):
        result.append(listdb[buffer[0]].popleft())

    if len(result) == 1:    
        return resp_encode(result[0])
    else:
        return resp_encode_arr(result)
