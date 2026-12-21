class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        p=set()
        a=set()
        n=len(heights)
        m=len(heights[0])

        for i in range(n):
            p.add((i,0))
            a.add((i,m-1))
        for j in range(m):
            p.add((0,j))
            a.add((n-1,j))

        q=[[i,j] for i,j in p]

        while q:
            i,j=q.pop()
            for i1, j1 in [(1,0),(0,1),(0,-1),(-1,0)]:
                i2=i1+i
                j2=j1+j
                if 0<=i2<n and 0<=j2<m and (i2,j2) not in p and heights[i2][j2]>=heights[i][j]:
                    p.add((i2,j2))
                    q.append([i2,j2])
        
        q=[[i,j] for i,j in a]

        while q:
            i,j=q.pop()
            for i1, j1 in [(1,0),(0,1),(0,-1),(-1,0)]:
                i2=i1+i
                j2=j1+j
                if 0<=i2<n and 0<=j2<m and (i2,j2) not in a and heights[i2][j2]>=heights[i][j]:
                    a.add((i2,j2))
                    q.append([i2,j2])
        
        return [list(i) for i in p & a]




        