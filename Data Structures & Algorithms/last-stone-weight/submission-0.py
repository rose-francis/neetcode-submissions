import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        for i in range(len(stones)):
            stones[i]*=-1
        
        heapq.heapify(stones)
        while len(stones)>1:
            y=-heapq.heappop(stones)
            x=-heapq.heappop(stones)
            if x<y:
                heapq.heappush(stones,x-y)
    

        if stones:
            return -stones[0]
        return 0