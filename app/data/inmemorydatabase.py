from typing import ClassVar
from collections import defaultdict

class InMemoryDatabase:
    keyvaluestore: ClassVar[dict[bytes, tuple[bytes, float | None]]] = {}
    listdb: ClassVar[defaultdict[bytes, list[bytes]]] = defaultdict(list)

