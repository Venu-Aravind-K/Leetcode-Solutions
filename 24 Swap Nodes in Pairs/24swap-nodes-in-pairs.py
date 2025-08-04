# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head == None:
            return head 
        Current = head
        length = 0
        while Current != None:
            length += 1
            Current = Current.next
        if length == 1:
            return head
        Current = head
        t = ListNode(None)
        newnode = t
        for i in range(length//2):
            temp = Current.next
            Current.next = temp.next
            temp.next = Current
            newnode.next = temp
            newnode = newnode.next.next 
            Current = Current.next
        return t.next