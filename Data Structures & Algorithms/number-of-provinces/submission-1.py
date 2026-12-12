class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n=len(isConnected)
        res=0
        q=deque()
        visited=[False]*n
        
        for i in range(n):
            if not visited[i]:
                res+=1
                visited[i]=True
                q.append(i)
                while q:
                    node=q.popleft()
                    for j in range(n):
                        if isConnected[node][j] and not visited[j]:
                            visited[j]=True
                            q.append(j)
        return res
