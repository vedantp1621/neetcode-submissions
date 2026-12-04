# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = curr = ListNode() # ptr to result list

        carry = 0
        while l1 or l2 or carry:
            # we need the values to add
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0

            # this is arithmetic we do on hand
            # we essentially add the 1 plus the two values
            # then we decide if that value is greater than 10, because then we have to carry the 1
            # then we write down the % 10 part and track the carry onto the next step
            val = v1 + v2 + carry
            carry = val // 10
            val = val % 10
            curr.next = ListNode(val)

            # move forward only if the respective list can
            curr = curr.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        
        return dummy.next


        