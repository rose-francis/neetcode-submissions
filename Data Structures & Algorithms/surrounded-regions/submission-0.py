class Solution:
    def solve(self, board: List[List[str]]) -> None:
        
        r=len(board)
        c=len(board[0])

        def dfs(i,j):
            if board[i][j]=="X" or board[i][j]=="#":
                return

            board[i][j]="#"

            if i-1>=0:
                dfs(i-1,j)
            if i+1<r:
                dfs(i+1,j)
            if j-1>=0:
                dfs(i,j-1)
            if j+1<c:
                dfs(i,j+1)
            
        
        for i in [0,r-1]:
            for j in range(c):
                if board[i][j]=="O":
                    dfs(i,j)
        
        for i in range(r):
            for j in [0,c-1]:
                if board[i][j]=="O":
                    dfs(i,j)
        
        for i in range(r):
            for j in range(c):
                if board[i][j]=="O":
                    board[i][j]="X"
                elif board[i][j]=="#":
                    board[i][j]="O"
        



