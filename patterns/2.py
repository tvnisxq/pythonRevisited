class Solution:
    def __init__(self, n):
        self.n = n

    def pattern(self):
        for i in range(1, self.n):
            for j in range(i):
                print("*", end="")
            print()

sol = Solution(5)
sol.pattern()
