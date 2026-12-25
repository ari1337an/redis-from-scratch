from typing import ClassVar
from collections import defaultdict, deque

class InMemoryDatabase:
    keyvaluestore: ClassVar[dict[bytes, tuple[bytes, float | None]]] = {}
    listdb: ClassVar[defaultdict[bytes, deque[bytes]]] = defaultdict(deque)

