# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = deque([(root)])
        reverse = False
        res = []
        while q:
            L = []
            for _ in range(len(q)):
                node = q.popleft()
                if node == None:
                    continue
                q.append(node.left)
                q.append(node.right)

                L.append(node.val)

            if L == []:
                break
            if reverse:
                L.reverse()
                res.append(L)
                reverse = False
            else:
                res.append(L)
                reverse = True

        return res