# Question:You are given an integer n, return the fibonacci series till the nth(0-based indexing) term. 
# Since the terms can become very large return the terms modulo 109+7.


class Solution:
    def fibonacciNumbers(self, n):
        # code here
        MOD = 10**9 + 7
        if n == 0:
            return [0]
        if n == 1:
            return [0, 1]

        fib = [0, 1]
        for i in range(2, n + 1):
            fib.append((fib[-1]+fib[-2])%MOD)
        return fib    
