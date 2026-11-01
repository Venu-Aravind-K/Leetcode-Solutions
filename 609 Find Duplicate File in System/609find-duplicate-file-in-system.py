from collections import defaultdict

class Solution:
    def findDuplicate(self, paths: List[str]) -> List[List[str]]:
        files = defaultdict(list)

        for path in paths:
            parts = path.split()
            directory = parts[0]

            for file in parts[1:]:
                name, content = file.split("(", 1)
                content = content[:-1]
                files[content].append(directory + "/" + name)

        return [group for group in files.values() if len(group) > 1]