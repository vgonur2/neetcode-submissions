class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return None
        elif len(nums) == 1:
            return nums[0]
        elif (len(nums) == 2):
            return max(nums)
        rob1 = nums[0]
        rob2 = max(nums[1], nums[0])
        for i in range(len(nums)-1):
            if i > 1:
                maximum = max(nums[i] + rob1, rob2)
                rob1 = rob2
                rob2 = maximum
        max1 = max(rob1, rob2)
        rob1 = nums[1]
        rob2 = max(nums[1], nums[2])
        
        
        for j in range(len(nums)):
            if j > 2:
                maximum = max(nums[j] + rob1, rob2)
                rob1 = rob2
                rob2 = maximum
        max2 = max(rob1, rob2)
        print(max1, max2)
        return max(max1, max2)
        