class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}
        for i in strs:
            if "".join(sorted(i)) not in map:
                map["".join(sorted(i))] = []
            map["".join(sorted(i))].append(i)
        return list(map.values())

            
            
            
