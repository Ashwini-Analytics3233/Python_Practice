## Question 6: Second Largest number
Given an array of integers, find the second largest distinct
element. If it does not exist, return -1.


class Solution:
    def getSecondLargest(self, arr: list[int]) -> int:
        nums=sorted (set(arr))
        if len(nums)<2:
            return -1
        return nums[-2]
