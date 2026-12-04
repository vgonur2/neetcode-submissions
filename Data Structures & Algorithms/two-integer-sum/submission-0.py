class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}
        for i in range(len(nums)):
            value_needed = target - nums[i]
            if value_needed in map.keys():
                return [map.get(value_needed), i]
            map[nums[i]] = i
            
