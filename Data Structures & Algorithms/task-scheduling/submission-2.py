class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        count = Counter(tasks)
        max_heap = []
        for c in count.values():
            max_heap.append(-c)
        heapq.heapify(max_heap)
        time = 0
        q = deque()
        while len(max_heap) > 0 or len(q) > 0:
            time += 1
            if len(max_heap) > 0:
                count = 1 + heapq.heappop(max_heap)
                if count != 0:
                    q.append([count, time+n])
            if q and q[0][1] == time:
                heapq.heappush(max_heap, q.popleft()[0])
        return time 
                


        




        