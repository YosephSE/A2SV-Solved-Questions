class Solution:
    def findClosestNumber(self, nums: list[int]) -> int:
        closest = nums[0]

        for i in nums:
            if abs(i) < abs(closest):
                closest = i
            elif abs(i) == abs(closest) and i > closest:
                closest = i

        return closest