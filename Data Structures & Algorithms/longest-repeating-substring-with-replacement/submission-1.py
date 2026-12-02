class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        right = 0
        max_count = 0
        map = {}
        while right < len(s):
            map[s[right]] = map.get(s[right],0)+1
            if (((right - left)+1) - max(map.values()) <= k):
                if (((right - left)+1) > max_count):
                    max_count = ((right - left)+1)
                right +=1
            else:
                map[s[left]] -= 1
                left +=1
                right+=1
        print(map)
        return max_count