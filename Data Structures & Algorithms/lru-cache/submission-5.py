class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value 
        self.prev = None
        self.next = None


class LRUCache:
    '''
    we build a cache which is able to track the LRU item for eviction when it gets to large
    when a cache item is accesed, its ranking in LRU should be reset 

    question is what data structures we will use: 
    for cache, we use a hash map (dict), because we need to track the key and updated value
    for track lru, we need a seperate queue. 

    how would that connection actually work. when you update hte state, you make the change etc
    you 

    '''

    # node operation helpers (all we do is take the prev and next pointers and add one in the middle)
    def remove(self, node):
        prev = node.prev
        nxt = node.next

        prev.next = nxt
        nxt.prev = prev

    def insert(self, node):
        prev = self.right.prev
        nxt = self.right

        prev.next = node
        nxt.prev = node

        node.prev = prev
        node.next = nxt

    def __init__(self, capacity: int): # init the LRU of size capacity
        self.cache = {} # we will enforce the cap restriction at all times
        self.capacity = capacity
        
        # LRU tracker
        self.left = Node(0, 0) # store these so that we dont have to do the traversal
        self.right = Node(0, 0)

        self.left.next = self.right
        self.right.prev = self.left
        

    def get(self, key: int) -> int: # we have to return the value, and update the LRU state
        if key in self.cache:
            node = self.cache[key]

            # update LRU state (remove and add)
            self.remove(node)
            self.insert(node)

            return node.value

        return -1

    def put(self, key: int, value: int) -> None: 

        # if key already exists
        if key in self.cache:
            self.remove(self.cache[key])
        
        self.cache[key] = Node(key, value)

        self.insert(self.cache[key])

        if len(self.cache) > self.capacity:
            lru = self.left.next # this is a pointer to a node

            self.remove(lru)

            del self.cache[lru.key]

    
    
        
        
        

        
