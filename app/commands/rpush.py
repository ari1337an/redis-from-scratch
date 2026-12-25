from app.data.inmemorydatabase import InMemoryDatabase
from app.literals import int_resp

database = InMemoryDatabase.keyvaluestore
listdb = InMemoryDatabase.listdb

def command_handle_rpush(buffer: list[bytes]):
    for i in range(1,len(buffer)):
        listdb[buffer[0]].append(buffer[i])
    return int_resp(len(listdb[buffer[0]]))