
class HashEntry[V]:
    def __init__(self, key: str, value: V) -> None:
        self.key = key
        self.value = value
    
    def __repr__(self) -> str:
        return f"({self.key} -> {self.value})"


class HashTable[V]:
    TOMBSTONE: HashEntry[V] = HashEntry("__TOMBSTONE__", None) # type: ignore
    
    def insert(self, key: str, value: V) -> None:
        # TODO: implement me
        pass
    
    def remove(self, key: str) -> V:
        # TODO: implement me
        pass
        
    def get(self, key: str) -> V:
        # TODO: implement me
        pass
        
    def contains(self, key: str) -> bool:
        # TODO: implement me
        return False
        
    def length(self) -> int:
        # TODO: implement me
        return 0
    
    def resize(self, new_capacity: int) -> None:
        # TODO: implement me
        pass

def main() -> None:
    hashtable = HashTable()
    
    for i in range(20):
        hashtable.insert(str(i), i)
    
    for i in range(20):
        print(hashtable.get(str(i)))

if __name__ == "__main__":
    main()
