# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        temp = head
        count = 0
        while temp != None:
            count = count + 1
            temp = temp.next
        pos = count - n
        if count == 1:
            head = head.next
            return head
        if n == count:
            return head.next
        temp = head
        for i in range(pos-1):
            temp = temp.next

        temp.next = temp.next.next  

        return head