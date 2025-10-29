from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        num1 = num2 = ""
        while l1 is not None or l2 is not None:
            if l1 is not None: num1 += str(l1.val); l1 = l1.next
            if l2 is not None: num2 += str(l2.val); l2 = l2.next
        print(num1, num2)
        sum = str(int(num1[::-1])+int(num2[::-1]))[::-1]
        ans = ListNode()
        while sum != "":
            ans.val = sum[0]
            ans.next = ListNode()
            sum = sum[1:]
        return ans

print(Solution.addTwoNumbers(Solution, [2,4,3], [5,6,4]))