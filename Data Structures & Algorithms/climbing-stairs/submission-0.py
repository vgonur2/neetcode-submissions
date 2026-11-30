class Solution:
    def climbStairs(self, n: int) -> int:
        arr = []
        for i in range(n+1):
            if i < 3:
                arr.append(i)
            else:
                arr.append(arr[len(arr)-1] + arr[len(arr)-2])
        return arr[-1]


        