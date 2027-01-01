from collections import OrderedDict

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.vals = OrderedDict()

    def get(self, key: int) -> int:
        #print(self.vals)
        if key in self.vals:
            self.vals.move_to_end(key)
            return self.vals[key]
        return -1

    def put(self, key: int, value: int) -> None:
        #print(self.vals)
        if len(self.vals) == self.capacity and key not in self.vals:
            self.vals.popitem(last = False)
        self.vals[key] = value
        self.vals.move_to_end(key)
        
