from typing import ClassVar
from collections import defaultdict, deque
import threading 

class WaitingClient:
    def __init__(self):
        self.event = threading.Event()
        self.result: bytes | None = None

class InMemoryDatabase:
    keyvaluestore: ClassVar[dict[bytes, tuple[bytes, float | None]]] = {}
    listdb: ClassVar[defaultdict[bytes, deque[bytes]]] = defaultdict(deque)
    listdb_waiting_queue: ClassVar[defaultdict[bytes, deque[WaitingClient]]] = defaultdict(deque)
    listdb_lock = threading.Lock()
    

