from app.data.inmemorydatabase import InMemoryDatabase
from app.resp import resp_encode_arr

database = InMemoryDatabase.keyvaluestore
listdb = InMemoryDatabase.listdb

def command_handle_lrange(buffer: list[bytes]):
    key = buffer[0]
    l = int(buffer[1].decode())
    r = int(buffer[2].decode())
    r += 1
    answer = listdb[key][l:r]
    print(answer)
    return resp_encode_arr(answer)
