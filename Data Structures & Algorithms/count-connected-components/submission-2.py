class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent=[i for i in range(n)]
        rank = [1]*n

        def find(x):
            if x!=parent[x]:
                parent[x]=find(parent[x])
            return parent[x]
        
        def union(x,y):
            p1=find(x)
            p2=find(y)

            if p1==p2:
                return False
            
            # if rank[p1]>rank[p2]:
            #     parent[p2]=p1
            #     rank[p1]+=rank[p2]
            # else:
            #     parent[p1]=p2
            #     rank[p2]+=rank[p1]
            parent[p2]=p1
            return True
        res=n
        for x,y in edges:
            res-=union(x,y)
        return res



        