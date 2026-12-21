class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        class Trie:
            def __init__(self):
                self.next=[None]*26
                self.end=False
        root=Trie()
        for word in words:
            curr=root
            for w in word:
                i=ord(w)-ord('a')
                if not curr.next[i]:
                    curr.next[i]= Trie()
                curr=curr.next[i]
            curr.end=True

        n=len(board)
        m=len(board[0])
        res=set()
        vis=[[False]*m for _ in range(n)]

        def dfs(node, i, j, word):
            if node.end:
                res.add(word)
            if not any(node.next) or not(0<=i<n and 0<=j<m) or vis[i][j]:
                return 
            
            a=ord(board[i][j])-ord('a')

            if node.next[a]:
                vis[i][j]=True
                for i1,j1 in [(0,1),(1,0),(0,-1),(-1,0)]:
                    i2=i1+i
                    j2=j1+j

                    dfs(node.next[a],i2,j2,word+board[i][j])
                vis[i][j]=False



        for i in range(n):
            for j in range(m):
                dfs(root,i,j, '')
        return list(res)
