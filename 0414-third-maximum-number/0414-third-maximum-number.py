class Solution(object):
    def thirdMax(self, nums):
        arr = sorted(set(nums), reverse=True)
        if len(arr) >= 3:
            return arr[2]
        return arr[0]
        