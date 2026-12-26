from app.data.inmemorydatabase import InMemoryDatabase
from app.literals import int_resp

database = InMemoryDatabase.keyvaluestore
listdb = InMemoryDatabase.listdb
list_db_lock = InMemoryDatabase.listdb_lock

def command_handle_llen(buffer: list[bytes]):
    with list_db_lock:
        return int_resp(len(listdb[buffer[0]]))