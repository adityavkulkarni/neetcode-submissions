class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.Q = []

    def check(self):
        while len(self.cache) >= self.capacity:
            if len(self.Q) > 0:
                r = self.Q.pop(0)
                if r in self.cache:
                    self.cache.pop(r)

    def get(self, key: int) -> int:
        # self.check()
        if key in self.cache:
            self.Q.remove(key)
            self.Q.append(key)
        return self.cache[key] if key in self.cache else -1

    def put(self, key: int, value: int) -> None:
        self.check()
        if key in self.cache:
            self.Q.remove(key)
        self.Q.append(key)
        self.cache[key] = value