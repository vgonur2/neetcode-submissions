class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        letter_totals = Counter(tasks)
        max_heap = []
        for i in letter_totals.values():
            max_heap.append(-i)
        heapq.heapify(max_heap)
        total = 0
        q = deque()
        while len(max_heap) > 0 or len(q) > 0:
            total +=1
            if len(max_heap) > 0:
                amt_left = (1 + heapq.heappop(max_heap))
                if amt_left != 0:
                    amt_till = total + n
                    q.append([amt_left,amt_till])
            if len(q) > 0:
                if q[0][1] == total:
                    heapq.heappush(max_heap, q.popleft()[0])
        return total


                


        




        