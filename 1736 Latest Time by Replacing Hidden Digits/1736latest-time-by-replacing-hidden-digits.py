class Solution:
    def maximumTime(self, time: str) -> str:
        c = 0
        new = ""
        for i in time:
            if i == '?':
                if c == 0:
                    if time[c+1] == '?' or int(time[c+1]) < 4:
                        new = new + '2'
                    else:
                        new = new + '1'
                elif c == 1:
                    if new[0] == '2':
                        new = new + '3'
                    else:
                        new = new + '9'
                elif c == 3:
                    new = new + '5'
                else:
                    new = new + '9'         
            else:
                new = new + time[c]
            c = c + 1
        return new
