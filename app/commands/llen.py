from app.data.inmemorydatabase import InMemoryDatabase
from app.literals import int_resp

database = InMemoryDatabase.keyvaluestore
listdb = InMemoryDatabase.listdb

def command_handle_llen(buffer: list[bytes]):
    return int_resp(len(listdb[buffer[0]]))