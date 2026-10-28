class Solution:
    def validIPAddress(self, queryIP: str) -> str:
        def is_ipv4(ip):
            parts = ip.split(".")

            if len(parts) != 4:
                return False

            for part in parts:
                if not part or not part.isdigit():
                    return False

                if len(part) > 1 and part[0] == "0":
                    return False

                if not 0 <= int(part) <= 255:
                    return False

            return True

        def is_ipv6(ip):
            parts = ip.split(":")

            if len(parts) != 8:
                return False

            valid_chars = set("0123456789abcdefABCDEF")

            for part in parts:
                if not 1 <= len(part) <= 4:
                    return False

                if any(char not in valid_chars for char in part):
                    return False

            return True

        if is_ipv4(queryIP):
            return "IPv4"

        if is_ipv6(queryIP):
            return "IPv6"

        return "Neither"