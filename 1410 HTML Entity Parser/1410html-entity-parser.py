class Solution:
    def entityParser(self, text: str) -> str:
        entities = {
            "&quot;": '"',
            "&apos;": "'",
            "&amp;": "&",
            "&gt;": ">",
            "&lt;": "<",
            "&frasl;": "/"
        }

        result = []
        i = 0

        while i < len(text):
            if text[i] == "&":
                matched = False

                for entity, replacement in entities.items():
                    if text.startswith(entity, i):
                        result.append(replacement)
                        i += len(entity)
                        matched = True
                        break

                if matched:
                    continue

            result.append(text[i])
            i += 1

        return "".join(result)