# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        s = ""
        Cur = head
        while Cur:
            s += str(Cur.val)
            Cur = Cur.next
        return s == s[::-1]