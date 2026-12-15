class Solution:
    def rob(self, nums: List[int]) -> int:
        
        dp=[-1]*len(nums)

        def dfs(i):
            if i>len(nums):
                return
            
            if (i+1)>len(nums)-1:
                one=0
            elif dp[i+1]==-1:
                one=dfs(i+1)
            else:
                two=dp[i+1]
            
            if (i+2)>len(nums)-1:
                two=0
            elif dp[i+2]==-1:
                two=dfs(i+2)
            else:
                two=dp[i+2]
            
            dp[i]=max(nums[i]+two, one)
            return dp[i]

        
        return dfs(0)
