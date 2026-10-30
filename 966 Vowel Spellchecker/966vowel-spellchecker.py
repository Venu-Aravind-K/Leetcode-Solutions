class Solution:
    def spellchecker(self, wordlist: List[str], queries: List[str]) -> List[str]:
        words = set(wordlist)
        case_map = {}
        vowel_map = {}

        def devowel(word):
            return "".join("*" if c in "aeiou" else c for c in word.lower())

        for word in wordlist:
            case_map.setdefault(word.lower(), word)
            vowel_map.setdefault(devowel(word), word)

        result = []

        for query in queries:
            if query in words:
                result.append(query)
            elif query.lower() in case_map:
                result.append(case_map[query.lower()])
            elif devowel(query) in vowel_map:
                result.append(vowel_map[devowel(query)])
            else:
                result.append("")

        return result