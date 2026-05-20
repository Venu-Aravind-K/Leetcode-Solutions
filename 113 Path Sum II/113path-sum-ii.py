# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> List[List[int]]:
        res = []
        def dfs(root, target, path):
            if not root:
                return
            path.append(root.val)
            if not root.left and not root.right and target == root.val:
                res.append(path[:])
            
            dfs(root.left, target - root.val, path)
            dfs(root.right, target - root.val, path)
            path.pop()
        path = dfs(root, targetSum, [])
        return res