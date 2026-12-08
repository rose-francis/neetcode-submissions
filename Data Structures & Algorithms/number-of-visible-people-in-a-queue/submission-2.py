class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        res=[]
        n=len(heights)
        for i in range(n):
            maxi=0
            count=0
            for j in range(i+1,n):
                if maxi<min(heights[i],heights[j]):
                    count+=1
                maxi=max(maxi, heights[j])
            res.append(count)

        return res