class Solution:
    def longestPalindrome(self, s: str) -> str:
        final_string_arr = [""]*len(s)
        final_string_arr[0] = s[0]
        global_count = 0
        word = ""
        
        for i in range(len(s)):
            string_length = 0
            for j in range(i):
                string = s[j:i+1]
                if (string[::-1] == string) & (len(string) > string_length):
                    final_string_arr[i] = string
                    string_length = len(string)
        return max(final_string_arr, key = len)

        
