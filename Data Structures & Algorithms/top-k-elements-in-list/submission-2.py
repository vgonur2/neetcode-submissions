class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map1 = Counter(nums)
        ranked = sorted(map1, key=map1.get, reverse=True)
        return ranked[:k]






                    

        