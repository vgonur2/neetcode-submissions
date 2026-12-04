class Solution:

    def encode(self, strs: List[str]) -> str:
        string = ""
        for i in strs:
            string += (i + "à")
        return string

    def decode(self, s: str) -> List[str]:
        array = []
        word = ""
        for i in s:
            if i != "à":
                word += i
            else:
                array.append(word)
                word = ""
        return array

