# Absolute Basic
class Solution:
    def __init__(self, n):
        self.n = n
    
    def pattern(self):
        for i in range(4):
            for j in range(4):
                print("*", end="")
            print()

sol = Solution(4)
sol.pattern()
