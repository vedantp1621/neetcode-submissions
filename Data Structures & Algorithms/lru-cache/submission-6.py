class Node:
    def __init__(self, key, value=None):
        self.value = value
        self.key = key
        self.prev = None
        self.nxt = None

class LRUCache:

    def __init__(self, capacity: int):
        # init local variables
        # cache is represented with dict (hashmap)

        self.capacity = capacity
        self.cache = {} # key:LLNode

        # somehow we have to track the LRU key to evict
        # to track LRU, we need some structure that will shift everything
        # something like a linked list where leftmost is LRU, and adding to the
        # right side shifts everything closer to LRU 

        # to update position of a cache item, we can link its node in the dict
        self.left = Node(0)
        self.right = Node(0) # left is LRU right is MRU
        self.left.nxt = self.right
        self.right.prev = self.left
        

    def get(self, key: int) -> int:
        # needs to return the value of the cache item
        # needs to update the LRU state
        if key in self.cache:
            node = self.cache[key]
            node.prev.nxt = node.nxt
            node.nxt.prev = node.prev

            node.prev = self.right.prev
            node.nxt = self.right

            self.right.prev.nxt = node
            self.right.prev = node

            return node.value
        return -1
        

    def put(self, key: int, value: int) -> None:
        # 1) update value of key if key exists
        # 2) or add key:value pair to cache
        # 3) check cache capacity limit and evict LRU

        if key not in self.cache:
            self.cache[key] = Node(key, value)
            newnode = self.cache[key]
            newnode.prev = self.right.prev
            newnode.nxt = self.right

            self.right.prev.nxt = newnode
            self.right.prev = newnode
        else:
            self.get(key)

        self.cache[key].value = value

        if len(self.cache) > self.capacity:
            # evict the node immediately next to left

            evict = self.left.nxt
            evict.nxt.prev = self.left
            self.left.nxt = evict.nxt
            
            del self.cache[evict.key]
            
        
