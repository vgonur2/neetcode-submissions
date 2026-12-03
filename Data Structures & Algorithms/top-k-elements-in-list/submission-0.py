class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map1 = Counter(nums)
        list1 = list(map1.keys())
        counter = 0
        output_list = []
        max_index = 0
        while counter < k:
            max1 = 0
            counter +=1
            for i in list1:
                if map1.get(i) >= max1:
                    max1 = map1.get(i)
                    max_index = list1.index(i)
                    print(max1, max_index)
            output_list.append(list1[max_index])
            list1.pop(max_index)
            
        return output_list






                    

        