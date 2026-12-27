
#  Question : Given an integer n, find the total sum of digits of all numbers from 1 to n.


class Solution:
    def sumOfDigits(self, n):  # Platform lo unna function name ikkada check chesko
        total = 0
        p = 1

        while p <= n:
            high = n // (p * 10)
            curr = (n // p) % 10
            low = n % p

            total += high * 45 * p
            total += (curr * (curr - 1) // 2) * p
            total += curr * (low + 1)

            p *= 10

        return total
