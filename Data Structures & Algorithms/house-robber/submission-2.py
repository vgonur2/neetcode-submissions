class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return None
        elif len(nums) == 1:
            return nums[0]
        rob1 = nums[0]
        rob2 = max(nums[1], nums[0])
        for i in range(len(nums)):
            if i > 1:
                maximum = max(nums[i] + rob1, rob2)
                rob1 = rob2
                rob2 = maximum
        return max(rob1, rob2)


           