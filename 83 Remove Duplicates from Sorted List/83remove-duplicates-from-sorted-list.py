# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head == None:
            return head
        newnode = head
        nextnode = head.next
        while nextnode != None:
            if newnode.val == nextnode.val:
                newnode.next = nextnode.next
            else:
                newnode=newnode.next
            nextnode=nextnode.next
        return head