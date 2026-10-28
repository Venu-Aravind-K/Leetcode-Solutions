class Codec:
    def serialize(self, root):
        values = []

        def preorder(node):
            if not node:
                return
            values.append(str(node.val))
            preorder(node.left)
            preorder(node.right)

        preorder(root)
        return ",".join(values)

    def deserialize(self, data):
        if not data:
            return None

        values = iter(map(int, data.split(",")))

        def build(upper=float("inf")):
            nonlocal values

            try:
                val = next(values)
            except StopIteration:
                return None

            if val >= upper:
                values = iter([val] + list(values))
                return None

            node = TreeNode(val)
            node.left = build(val)
            node.right = build(upper)
            return node

        return build()