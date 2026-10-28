class Codec:
    def __init__(self):
        self.url_to_code = {}
        self.code_to_url = {}
        self.next_code = 0
        self.chars = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def encode(self, longUrl: str) -> str:
        if longUrl not in self.url_to_code:
            code = self._to_base62(self.next_code)
            self.next_code += 1
            self.url_to_code[longUrl] = code
            self.code_to_url[code] = longUrl

        return "http://tinyurl.com/" + self.url_to_code[longUrl]

    def decode(self, shortUrl: str) -> str:
        code = shortUrl.rsplit("/", 1)[-1]
        return self.code_to_url[code]

    def _to_base62(self, number: int) -> str:
        if number == 0:
            return "0"

        result = []

        while number:
            result.append(self.chars[number % 62])
            number //= 62

        return "".join(reversed(result))