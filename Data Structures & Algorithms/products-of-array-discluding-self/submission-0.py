class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        zeros = 0
        for num in nums:
            if num != 0:
                product *= num
            else:
                zeros += 1
        
        if zeros >= 2:
            return [0] * len(nums)
        
        result = []
        for i in range(len(nums)):
            if zeros == 0:
                result.append(int(product/nums[i]))
            elif nums[i] != 0:
                result.append(0)
            else:
                result.append(product)
                
        return result