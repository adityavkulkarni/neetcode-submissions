class HashTable:
    def __init__(self, capacity: int):
        if capacity <= 1:
            raise ValueError("Capacity must be greater than 1.")
        self.capacity = capacity
        self.size = 0
        self.buckets = [[] for _ in range(capacity)]  # list of lists for chaining

    def _hash(self, key: int) -> int:
        """Compute hash index using modulo on capacity."""
        return key % self.capacity

    def get(self, key: int) -> int:
        """Retrieve value for given key; return -1 if not found."""
        index = self._hash(key)
        for k, v in self.buckets[index]:
            if k == key:
                return v
        return -1

    def insert(self, key: int, value: int) -> None:
        """Insert key-value pair. Overwrite if key exists."""
        index = self._hash(key)
        bucket = self.buckets[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)  # update instead of append
                return

        # Key is not present → insert
        bucket.append((key, value))
        self.size += 1

        # Check load factor and resize if necessary
        if self.size / self.capacity >= 0.5:
            self.resize()

    def remove(self, key: int) -> bool:
        """Remove key-value pair and return True if removed, else False."""
        index = self._hash(key)
        bucket = self.buckets[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self.size -= 1
                return True
        return False

    def getSize(self) -> int:
        """Return number of elements stored."""
        return self.size

    def getCapacity(self) -> int:
        """Return current capacity."""
        return self.capacity

    def resize(self) -> None:
        """Double the capacity and rehash all keys."""
        old_buckets = self.buckets
        self.capacity *= 2
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0  # will recalc as we insert

        for bucket in old_buckets:
            for key, value in bucket:
                self.insert(key, value)


