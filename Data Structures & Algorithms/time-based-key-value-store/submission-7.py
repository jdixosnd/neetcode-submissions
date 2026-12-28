from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.tm = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:     
        self.tm[key].append((timestamp,value))

        
    def get(self, key: str, timestamp: int) -> str:
        value = None
        if key in self.tm:
            left = 0
            right = len(self.tm[key])
            while left < right:
                mid = left + (right-left) // 2
                if self.tm[key][mid][0] <= timestamp:
                    value =  self.tm[key][mid][1]
                    left = mid +1
                else:
                    right = mid 
            
        return value if value is not None else ""
                

        
