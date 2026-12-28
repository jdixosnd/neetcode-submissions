from collections import defaultdict

class Node:
    def __init__(self,key,val=0):
        self.key = key
        self.val = val
        self.prv = None
        self.nxt =  None


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.lru_map = defaultdict()
        self.DummyHead = Node(0)
        self.DummyTail = Node(-1)
        self.DummyHead.nxt = self.DummyTail
        self.DummyTail.prv = self.DummyHead
    
    def __remove__(self,node):
        node.prv.nxt = node.nxt
        node.nxt.prv = node.prv
    
    def __add_to_head__(self,node):
        node.nxt = self.DummyHead.nxt
        node.prv = self.DummyHead
        node.nxt.prv = node
        self.DummyHead.nxt = node


    def get(self, key: int) -> int:
        if key not in  self.lru_map:
            return -1
        else:
            node= self.lru_map[key]
            self.__remove__(node)
            self.__add_to_head__(node)
            return  node.val

    def put(self, key: int, value: int) -> None:
        if key in self.lru_map:
            node =  self.lru_map[key]
            self.__remove__(node)
            
        elif len( self.lru_map) >= self.capacity :
            del  self.lru_map[self.DummyTail.prv.key]
            self.__remove__(self.DummyTail.prv)
        
        node = Node(key=key,val=value)
        self.__add_to_head__(node)
        self.lru_map[key] = node
            

