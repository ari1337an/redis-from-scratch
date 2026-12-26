from app.data.inmemorydatabase import InMemoryDatabase, WaitingClient
from app.literals import null_array_resp

from app.resp import resp_encode_arr

database = InMemoryDatabase.keyvaluestore
listdb = InMemoryDatabase.listdb
listdb_waiting_queue = InMemoryDatabase.listdb_waiting_queue
lock = InMemoryDatabase.listdb_lock

def command_handle_blpop(buffer: list[bytes]):
    keyname = buffer[0]
    timeneed = float(buffer[1].decode())

    with lock:
        if len(listdb[keyname]) > 0:
            val = listdb[keyname].popleft()
            return resp_encode_arr([keyname, val])

        waiting_client = WaitingClient()
        listdb_waiting_queue[keyname].append(waiting_client)


    # Lock released 
    if timeneed == 0:
        # indefinite
        waiting_client.event.wait()
    else:
        if not waiting_client.event.wait(timeneed):
            with lock:
                if waiting_client.result is None:
                    listdb_waiting_queue[keyname].remove(waiting_client)
                    return null_array_resp()


    assert waiting_client.result is not None
    return resp_encode_arr([keyname, waiting_client.result])