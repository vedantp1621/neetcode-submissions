"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':    
        oldToCopy = {None: None} # index: object

        # first traversal create the link:
        curr = head
        while curr:        
            oldToCopy[curr] = Node(curr.val) # original node: copy of node
            curr = curr.next

        # we bascialyl created a map of orig node => copy of node, so we can easily transfer the ptrs

        curr = head 
        while curr:
            oldToCopy[curr].next = oldToCopy.get(curr.next) # take the copy node for this orig node
                                                            # set its next ptr to the copy at the next ptr
                                                            # for the orig
            oldToCopy[curr].random = oldToCopy.get(curr.random)
            curr = curr.next
        return oldToCopy[head]







