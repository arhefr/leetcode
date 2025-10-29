from typing import List
from heapq import heapify

class Packet:
    def __init__(self, source: int, destination: int, timestamp: int):
        self.source = source
        self.destination = destination
        self.timestamp = timestamp

class Router:

    def __init__(self, memoryLimit: int):
        self.memoryLimit = memoryLimit
        self.cache = {}
        self.query = []

    def addPacket(self, source: int, destination: int, timestamp: int) -> bool:
        packet = Packet(source, destination, timestamp)
        if packet in self.cache: return False
        
        self.cache[source+destination+timestamp] = packet


    def forwardPacket(self) -> List[int]:
        lru = self.oldest.next
        if lru is self.newest: return []

        self.NodeRemove(lru)
        del self.cache[lru.key]
        return [lru.val.source, lru.val.destination, lru.val.timestamp]

    def getCount(self, destination: int, startTime: int, endTime: int) -> int:
        return len(self.cache)