class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []

        i = 0
        parts = path.split('/')

        while i < len(parts):
            if parts[i] == '':
                i += 1
            elif parts[i] == '.':
                i += 1
            elif parts[i] == '..':
                if stack:
                    stack.pop() 
                i += 1
            else:
                stack.append(parts[i])
                i += 1
            
        res = ""

        for i in stack:
            res += "/" + str(i)
        
        if res == "":
            res += "/"
    
        return res