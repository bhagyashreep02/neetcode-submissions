class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prereq = defaultdict(list)
        visited = set()

        for a,b in prerequisites:
            prereq[a].append(b)

        def dfs(i):
            if i in visited:
                return False

            if not prereq[i]:
                return True

            visited.add(i)

            for node in prereq[i]:
                if not dfs(node):
                    return False

            visited.remove(i)
            prereq[i] = []

            return True

        for i in range(numCourses):
            if not dfs(i):
                return False

        return True