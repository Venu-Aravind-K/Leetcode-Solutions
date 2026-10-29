from typing import List

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        parent = {}
        rank = {}

        def find(x):
            if x not in parent:
                parent[x] = x
                rank[x] = 0

            if parent[x] != x:
                parent[x] = find(parent[x])

            return parent[x]

        def union(a, b):
            root_a = find(a)
            root_b = find(b)

            if root_a == root_b:
                return

            if rank[root_a] < rank[root_b]:
                parent[root_a] = root_b
            elif rank[root_a] > rank[root_b]:
                parent[root_b] = root_a
            else:
                parent[root_b] = root_a
                rank[root_a] += 1

        email_to_name = {}

        for account in accounts:
            name = account[0]
            emails = account[1:]

            for email in emails:
                email_to_name[email] = name
                find(email)

            for email in emails[1:]:
                union(emails[0], email)

        groups = {}

        for email in email_to_name:
            root = find(email)
            groups.setdefault(root, []).append(email)

        result = []

        for emails in groups.values():
            emails.sort()
            result.append([email_to_name[emails[0]]] + emails)

        return result