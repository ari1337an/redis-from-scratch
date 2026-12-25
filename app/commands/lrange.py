from app.data.inmemorydatabase import InMemoryDatabase
from app.resp import resp_encode_arr

database = InMemoryDatabase.keyvaluestore
listdb = InMemoryDatabase.listdb

def command_handle_lrange(buffer: list[bytes]):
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
    answer = listdb[key][l:r]
    print(answer)
    return resp_encode_arr(answer)

# 1 2 3 4 5 6 7
# 0 1 2 3 4 5 6
