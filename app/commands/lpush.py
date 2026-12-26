from app.data.inmemorydatabase import InMemoryDatabase
from app.literals import int_resp

database = InMemoryDatabase.keyvaluestore
listdb = InMemoryDatabase.listdb
listdb_waiting_queue = InMemoryDatabase.listdb_waiting_queue
listdb_lock = InMemoryDatabase.listdb_lock

def command_handle_lpush(buffer: list[bytes]):
    keyname = buffer[0]

    with listdb_lock:
        for i in range(1,len(buffer)):
            listdb[buffer[0]].appendleft(buffer[i])

        result = int_resp(len(listdb[buffer[0]])) 

        # Server all the waiting clients in FIFO order
        while listdb_waiting_queue[keyname] and listdb[keyname]:
            client = listdb_waiting_queue[keyname].popleft()
            client.result = listdb[keyname].popleft()
            client.event.set()

        return result