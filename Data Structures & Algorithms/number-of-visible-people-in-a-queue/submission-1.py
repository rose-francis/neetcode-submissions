class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        res=[]
        n=len(heights)
        for i,h in enumerate(heights):
            maxi=0
            count=0
            for j in range(i+1,len(heights)):
                if maxi<min(h,heights[j]):
                    count+=1
                maxi=max(maxi, heights[j])
            res.append(count)
            
        return res