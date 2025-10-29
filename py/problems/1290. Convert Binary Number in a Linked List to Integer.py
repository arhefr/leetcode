from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def getDecimalValue(self, head: Optional[ListNode]) -> int:
        binnum = str(head.val)
        while head.next is not None:
            head = head.next
            binnum += str(head.val)
        return int(binnum, 2)