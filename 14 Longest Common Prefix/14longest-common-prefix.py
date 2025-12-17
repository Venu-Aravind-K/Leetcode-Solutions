class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if "" in strs:
            return ""
        length = len(strs)
        output = ""
        j = 0
        if length == 1:
            return strs[0]
        for i in range(length-1):
            if i == 0:
                for j in range(min(len(strs[i]),len(strs[i+1]))):
                    if strs[i][j] == strs[i+1][j]:
                        output = output + strs[i][j]
                    else:
                        break
                print(output)
            else:
                Final = ""
                for j in range(min(len(strs[i+1]),len(output))):
                    if output[j] == strs[i+1][j]:
                        Final = Final + output[j] 
                    else:
                        break
                    print(Final)
                output = Final
                print(output)
        return output