class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for i in range(len(asteroids)):
            destroyed = False
            
            while stack and stack[-1] > 0 and asteroids[i] < 0:
                if stack[-1] > abs(asteroids[i]):
                    break
                elif stack[-1] == abs(asteroids[i]):
                    stack.pop()
                    destroyed = True
                    break
                else:
                    stack.pop()
            
            if not destroyed and (not stack or asteroids[i] > 0 or stack[-1] < 0):
                stack.append(asteroids[i])
        
        return stack