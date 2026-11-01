from itertools import combinations

class CombinationIterator:

    def __init__(self, characters: str, combinationLength: int):
        self.combinations = iter(combinations(characters, combinationLength))
        self.next_combination = None

    def hasNext(self) -> bool:
        if self.next_combination is not None:
            return True

        try:
            self.next_combination = next(self.combinations)
            return True
        except StopIteration:
            return False

    def next(self) -> str:
        if not self.hasNext():
            return ""

        result = "".join(self.next_combination)
        self.next_combination = None

        return result