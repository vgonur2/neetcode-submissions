class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_map = {}
        s2_map = {}
        left = 0
        right = len(s1)-1
        s1_map = Counter(s1)
        while right <= len(s2)-1:
            word = s2[left:right+1]
            s2_map = Counter(word)
            if s2_map == s1_map:
                return True
            left +=1
            right +=1
        return False


        

        