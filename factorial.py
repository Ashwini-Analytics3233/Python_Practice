# Question: Given a positive  integer n, find the factorial of n?




class Solution:
    def factorial(self, n: int) -> int:
        result=1
        for i in range(1,n+1):
            result = result * i
        return result   