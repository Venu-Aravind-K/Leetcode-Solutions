class Solution:
    def smallestFromLeaf(self, root: Optional[TreeNode]) -> str:
        best = None

        def dfs(node, path):
            nonlocal best

            if not node:
                return

            path.append(chr(node.val + ord("a")))

            if not node.left and not node.right:
                candidate = "".join(reversed(path))
                if best is None or candidate < best:
                    best = candidate

            dfs(node.left, path)
            dfs(node.right, path)

            path.pop()

        dfs(root, [])
        return best