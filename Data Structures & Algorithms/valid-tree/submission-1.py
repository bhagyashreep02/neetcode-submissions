class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        al={i:[] for i in range(n)}
        vis=set()

        for u,v in edges:
            al[v].append(u)
            al[u].append(v)

        def dfs(i, prev):
            if i in vis:
                return False
            vis.add(i)
            for node in al[i]:
                if node==prev:
                    continue
                if not dfs(node,i):
                    return False
            return True
        
        return dfs(0,-1) and len(vis)==n


        