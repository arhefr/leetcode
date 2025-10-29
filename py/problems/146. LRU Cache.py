

def put(self, key: int, value: int) -> None:
    if key in self.cache:
        self.remove(self.cache[key])
    self.cache[key] = Node(key, value)
    self.insert(self.cache[key])

    if len(self.cache) > self.cap:
        lru = self.oldest.next
        self.remove(lru)
        del self.cache[lru.key]


def put(self, key, val):
    if key in self.cache:
        self.remove(self.cache[key])
    self.cache[key] = Node(key, val)
    self.insert(self.cache[key])

    if len(self.cache) > self.cap:
        lru = self.last.next
        self.remove(lru)
        del self.cache[lru.key]
