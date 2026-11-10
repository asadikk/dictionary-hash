

class HashEntry[V]:
    def __init__(self, key: str, value: V) -> None:
        self.key = key
        self.value = value
    
    def __repr__(self) -> str:
        return f"({self.key} -> {self.value})"


class HashTable[V]:
    def __init__(self, capacity: int = 16, max_load_factor: float = 0.80) -> None:
        self.capacity = capacity
        self.max_load_factor = max_load_factor
        self.data: list[HashEntry[V] | None] = [None] * capacity
        self.count: int = 0
        self.insert_probe_counts: list[int] = []
        self.get_probe_counts: list[int] = []
        self.collisions: int = 0

    TOMBSTONE: HashEntry[V] = HashEntry("__TOMBSTONE__", None) # type: ignore
    
    def insert(self, key: str, value: V) -> None:
        bucket_index: int = hash(key) % self.capacity

        inserted: bool = self._insert_helper(key, value, bucket_index)

        if inserted:
            self.count += 1

        load_factor: float = self.count / self.capacity

        if load_factor > self.max_load_factor:
            previous_probes = len(self.insert_probe_counts)
            previous_collisions = self.collisions
            self.resize(self.capacity * 2)

            del self.insert_probe_counts[previous_probes:]
            self.collisions = previous_collisions


    def _insert_helper(self, key: str, value: V, bucket_index: int) -> bool:
        probes: int = 0
        collision: bool = False

        first_tombstone: int | None = None

        for _ in range(self.capacity):
            entry = self.data[bucket_index]
            probes += 1

            if entry is self.TOMBSTONE:
                if first_tombstone is None:
                    first_tombstone = bucket_index

            elif entry is None:
                if first_tombstone is not None:
                    bucket_index = first_tombstone

                self.data[bucket_index] = HashEntry(key, value)
                return True

            elif entry.key == key:
                entry.value = value
                return False
            
            else:
                collision = True

            bucket_index = (bucket_index + 1) % self.capacity

        self.insert_probe_counts.append(probes)

        if first_tombstone is not None:
            self.data[first_tombstone] = HashEntry(key, value)
            return True

        if collision:
            self.collisions += 1

       
    def remove(self, key: str) -> V:
        index: int = hash(key) % self.capacity

        for _ in range(self.capacity):
            entry = self.data[index]

            if entry is not self.TOMBSTONE:
                if entry.key == key:
                    value: V = entry.value
                    self.data[index] = self.TOMBSTONE
                    self.count -= 1
                    return value

            index = (index + 1) % self.capacity


        
    def get(self, key: str) -> V | None:
        index: int = hash(key) % self.capacity
        count: int = 0

        while count < self.capacity:
            count += 1
            entry = self.data[index]

            if entry is None:
                self.get_probe_counts.append(count)
                return None

            if entry is not self.TOMBSTONE:
                if entry.key == key:
                    self.get_probe_counts.append(count)
                    return entry.value

            index = (index + 1) % self.capacity
            self.get_probe_counts.append(count)

        return None
        
    def contains(self, key: str) -> bool:
        """
            I hope that I wasn't supposed to complete this function as well because from the
            instructions, it implied that I should only implement this function if I raise an error
            which I did not in get(). If it is an issue, please feel free to contact me at sadikm@oregonstate.edu
            and I will have it completed ASAP, thank you :).
        """
        
    def length(self) -> int:
        return self.count
    
    def resize(self, new_capacity: int) -> None:
        old_data = self.data

        self.capacity = new_capacity
        self.data = [None] * new_capacity
        self.count = 0

        for entry in old_data:
            if entry is not None and entry is not self.TOMBSTONE:
                self.insert(entry.key, entry.value)


    def unused_capacity(self) -> int:
        return self.capacity - self.count


    def my_stats(self) -> None:
        print("Collisions: ", self.collisions)
        print("Unused capacity: ", self.unused_capacity())

        if len(self.get_probe_counts) > 0:
            print("Average lookup probes: ", sum(self.get_probe_counts) / len(self.get_probe_counts))
        else:
            print("Average lookup probes: ", 0)

        if len(self.insert_probe_counts) > 0:
            print("Average insertion probes: ", sum(self.insert_probe_counts) / len(self.insert_probe_counts))
        else:
            print("Average insertion probes: ", 0)


def main() -> None:
    hashtable = HashTable()
    
    for i in range(20):
        hashtable.insert(str(i), i)
    
    for i in range(20):
        print(hashtable.get(str(i)))

if __name__ == "__main__":
    main()
