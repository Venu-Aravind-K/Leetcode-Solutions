class Solution:
    def maskPII(self, s: str) -> str:
        if "@" in s:
            name, domain = s.split("@")
            return name[0].lower() + "*****" + name[-1].lower() + "@" + domain.lower()

        digits = "".join(char for char in s if char.isdigit())
        local = "***-***-" + digits[-4:]

        if len(digits) == 10:
            return local
        return "+" + "*" * (len(digits) - 10) + "-" + local