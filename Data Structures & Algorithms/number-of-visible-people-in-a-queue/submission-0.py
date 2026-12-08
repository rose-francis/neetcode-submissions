class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        res=[0]*len(heights)
        for i,h in enumerate(heights):
            maxi=0
            count=0
            for j in range(i+1,len(heights)):
                if j==i+1:
                    count+=1
                elif maxi<min(h,heights[j]):
                    count+=1
                maxi=max(maxi, heights[j])
            res[i]=count
        return res