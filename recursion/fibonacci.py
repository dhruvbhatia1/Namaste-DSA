#509
class Solution:
    def fib(self, n: int) -> int:
        if n == 0:
            return 0
        elif n == 1:
            return 1
        else:
            return self.fib(n-1) + self.fib(n-2)
    def fib_iterative(self, n: int) -> int:
        if  n == 0:
            return 0
        elif n == 1:
            return 1
        else:
            a,b = 0,1
            for i in range(2,n+1):
                a,b = b,a+b
            return b

print(Solution().fib(5))  # Output: 5
print(Solution().fib_iterative(5))  # Output: 5