class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        

        minimum = 1
        maximum = max(piles)
        global_val = 1000000001
        count = 0 
        while minimum <= maximum: # needed to fix this logic
            counter = 0
            mid = (maximum + minimum)//2 # Needed to fix this logic 
            for i in range(len(piles)):
                counter += math.ceil(piles[i]/mid)
            if (counter <= h):
                if (mid < global_val):
                    global_val = mid
                    maximum = mid-1
                maximum = mid-1

            else:
                minimum = mid+1
        return global_val








            

