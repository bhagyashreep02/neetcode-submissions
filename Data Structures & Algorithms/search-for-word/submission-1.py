class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        n=len(board)
        m=len(board[0])
        l=len(word)
        di=[(0,1),(1,0),(0,-1),(-1,0)]

        def dfs(i,j,k):
            if k==l:
                return True
            res=False
            if 0<=i<n and 0<=j<m and board[i][j]==word[k]:
                board[i][j]="*"
                for a,b in di:
                    if dfs(i+a,j+b,k+1):
                        res=True
                        break
                board[i][j]=word[k]

            return res




        for i in range(n):
            for j in range(m):
                if dfs(i,j,0):
                    return True
        return False
