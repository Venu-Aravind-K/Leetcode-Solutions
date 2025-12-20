# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        L = []
        for i,j  in enumerate(lists):
            cur = lists[i]
            while cur != None:
                L.append(cur.val)
                cur = cur.next
        new = ListNode()
        Head = new
        L.sort()
        for i in L:
            new.next = ListNode(i)
            new = new.next
        new.next = None
        return Head.next