class Solution:
    def countSubstrings(self, s: str) -> int:
        pali_arr = []
        left_odd = 0
        right_odd = 0
        counter_odd = 0
        left_even = 0
        counter_even = 0
        right_even = 1
        for i in s:
            counter_odd +=1
            while (left_odd >= 0 and right_odd < len(s)) and (s[left_odd] == s[right_odd]):
                pali_arr.append(s[left_odd:right_odd+1])
                left_odd -=1 
                right_odd +=1
            left_odd = counter_odd
            right_odd = counter_odd
        
        for i in s:
            counter_even +=1
            while (left_even >= 0 and right_even < len(s)) and (s[left_even] == s[right_even]):
                pali_arr.append(s[left_even:right_even+1])
                left_even -=1 
                right_even +=1
            left_even = counter_even
            right_even = counter_even+1
        
        return len(pali_arr)



