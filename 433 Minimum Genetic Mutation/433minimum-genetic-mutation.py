class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: List[str]) -> int:
        bank_set = set(bank)

        if endGene not in bank_set:
            return -1

        queue = [(startGene, 0)]
        visited = {startGene}
        genes = "ACGT"

        while queue:
            gene, steps = queue.pop(0)

            if gene == endGene:
                return steps

            for i in range(len(gene)):
                for char in genes:
                    if char == gene[i]:
                        continue

                    mutated = gene[:i] + char + gene[i + 1:]

                    if mutated in bank_set and mutated not in visited:
                        visited.add(mutated)
                        queue.append((mutated, steps + 1))

        return -1