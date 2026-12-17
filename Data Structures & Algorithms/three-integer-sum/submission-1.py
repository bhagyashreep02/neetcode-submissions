class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        a_set = set()
        for i in range(len(nums)):
            r = len(nums)-1
            l = i+1
            while l < r:
                target = nums[i]+nums[r]+nums[l]
                if target == 0:
                    a_set.add(tuple(sorted([nums[i],nums[r],nums[l]])))
                    r-=1
                    l+=1
                if target > 0:
                    r-=1
                elif target < 0:
                    l+=1

        return([list(i) for i in a_set])
