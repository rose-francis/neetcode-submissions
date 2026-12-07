class Solution:
    def jump(self, nums: List[int]) -> int:
        if len(nums)==1:
            return 0
        l=0
        r=0
        m=0
        count=0
        while l<len(nums)-1:
            if r==len(nums)-1:
                break
            if nums[l]+l>m:
                m=nums[l]+l
            l+=1
            if l>r:
                r=m
                count+=1
                m=0
    
        return count

        