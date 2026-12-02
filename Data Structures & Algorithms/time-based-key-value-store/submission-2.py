from collections import defaultdict

class TimeMap:

    def __init__(self):
        self.hashmap = defaultdict(list)          # key -> [(timestamp, value), ...] in increasing order

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hashmap[key].append((timestamp, value))  # timestamps arrive increasing, so the list stays sorted

    def get(self, key: str, timestamp: int) -> str:
        pairs = self.hashmap.get(key, [])         # .get doesn't insert an empty list for unknown keys
        lo, hi = 0, len(pairs) - 1
        best = ""                                 # the answer if no timestamp is <= the target
        while lo <= hi:
            mid = (lo + hi) // 2
            ts, value = pairs[mid]
            if ts <= timestamp:
                best = value                      # valid candidate; remember it
                lo = mid + 1                      # a later one might also be valid, so go right
            else:
                hi = mid - 1                      # too new, so go left
        return best
                
            



        
