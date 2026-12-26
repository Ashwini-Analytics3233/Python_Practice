# Question 5: Inverted Right Angle Triangle Pattern
# Given an integer n, print n rows of stars,
# starting with n stars and decreasing by one each row.

class Solution:
    def rightPattern(self, n: int) -> None:
        for i in range(n, 0, -1):
            print("*" * i)
