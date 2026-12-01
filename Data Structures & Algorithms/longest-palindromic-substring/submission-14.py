class Solution:
    def longestPalindrome(self, s: str) -> str:
        global_length = 0
        word = ""
        if len(s) == 1:
            return s[0]
        for i in range(len(s)+1):
            for j in range(i):
                string = s[j:i+1]
                if (string[::-1] == string):
                    if len(string) > global_length:
                        global_length = len(string)
                        word = string
        return word

        
