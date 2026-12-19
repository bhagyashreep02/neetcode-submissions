class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        res=len(nums)
        for i in range(len(nums)):
            res=res^i
        for i in nums:
            res=res^i
        return res