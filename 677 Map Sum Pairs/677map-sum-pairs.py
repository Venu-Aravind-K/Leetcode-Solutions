class MapSum:
    def __init__(self):
        self.values = {}
        self.root = {}

    def insert(self, key: str, val: int) -> None:
        difference = val - self.values.get(key, 0)
        self.values[key] = val

        node = self.root
        node["sum"] = node.get("sum", 0) + difference

        for char in key:
            if char not in node:
                node[char] = {}

            node = node[char]
            node["sum"] = node.get("sum", 0) + difference

    def sum(self, prefix: str) -> int:
        node = self.root

        for char in prefix:
            if char not in node:
                return 0
            node = node[char]

        return node.get("sum", 0)