class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        cur_string = ""
        cur_num = 0
        i = 0
        
        while i < len(s):
            if s[i].isdigit():
                cur_num = cur_num * 10 + int(s[i])
                
            elif s[i] == "[":
                stack.append([cur_num, cur_string])
                cur_string = ""
                cur_num = 0

            elif s[i] == "]":
                repeat, prev_string = stack.pop()
                cur_string = prev_string + (cur_string * repeat)

            else:
                cur_string += s[i]
            
            i += 1

        return cur_string