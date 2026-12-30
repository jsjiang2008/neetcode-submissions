class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = set()
        for i in range(len(nums)):
            seen = set()
            for j in range(i + 1, len(nums)):
                numK = -(nums[i] + nums[j])
                if numK in seen:
                    result.add((nums[i], nums[j], numK))     
                seen.add(nums[j])

        return [list(t) for t in result]