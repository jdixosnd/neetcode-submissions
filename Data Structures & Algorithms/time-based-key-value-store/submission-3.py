from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.tm = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:     

        self.tm[key].append((timestamp,value))
        

    def get(self, key: str, timestamp: int) -> str:
        if key in self.tm:
            values = self.tm[key]
            left = 0
            right = len(values)-1
            tempval = ""
            while left <= right:
                mid = left + (right- left) //2 
                if values[mid][0] == timestamp:
                    return values[mid][1]
                elif values[mid][0] > timestamp:
                    right = mid-1
                else:
                    tempval = values[mid][1]
                    left = mid+1
            return tempval
        else:
            return ""
                

        
