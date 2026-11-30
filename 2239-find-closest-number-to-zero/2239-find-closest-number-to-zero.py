class Solution:
    def findClosestNumber(self, nums: list[int]) -> int:
        pos_close = float('inf')
        neg_close = float('-inf')
        for i in nums:
            if i == 0:
                return 0
            if i < 0 and i > neg_close:
                neg_close = i
            elif i > 0 and i < pos_close:
                pos_close = i
        if abs(neg_close) == pos_close:
            return pos_close
        else:
            return pos_close if pos_close < abs(neg_close) else neg_close
        