class TimeMap:

    def __init__(self):
        self.hashmap = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hashmap[key].append((timestamp,value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hashmap:
            return ''
        else:
            lo,hi = 0,len(self.hashmap[key])-1
            mid = 0
            best = ""
            while lo<=hi:
                mid = (lo + hi)//2
                ts,value = self.hashmap[key][mid]
                if (ts <= timestamp):
                    best = value
                    lo = mid+1
                elif(ts>timestamp):
                    hi = mid-1
            return best
                
            



        
