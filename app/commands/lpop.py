from app.data.inmemorydatabase import InMemoryDatabase
from app.resp import resp_encode
database = InMemoryDatabase.keyvaluestore
listdb = InMemoryDatabase.listdb

def command_handle_lpop(buffer: list[bytes]):
    item = listdb[buffer[0]].popleft()
    return resp_encode(item)