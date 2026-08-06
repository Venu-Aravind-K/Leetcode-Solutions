# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        L = []
        cur = head
        while cur:
            L.append(cur.val)
            cur = cur.next

        L2 = []
        for i in range(left - 1, right):
            L2.append(L[i])

        L2.reverse()

        res = []
        for i in range(left - 1):
            res.append(L[i])
        for i in L2:
            res.append(i)
        for i in range(right, len(L)):
            res.append(L[i])

        result = ListNode(res[0])
        dummy = result
        for i in range(1, len(res)):
            result.next = ListNode(res[i])
            result = result.next
        return dummy