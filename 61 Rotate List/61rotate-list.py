# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if head == None:
            return head
        if head.next == None:
            return head
        if k == 0:
            return head
        Cur = head
        tail = head
        n = 1
        while tail.next != None:
            n = n + 1
            tail = tail.next
        tail.next = head
        tail = tail.next
        k = k % n
        steps = n - k 
        for i in range(steps - 1):
            tail = tail.next
        head_node = tail.next
        tail.next = None
        return head_node