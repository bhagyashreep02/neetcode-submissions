class Solution:
    def isValid(self, s: str) -> bool:
        parent = {')': '(', ']': '[', '}': '{'}
        stack = []

        for i in s:
            if i in parent:
                if stack and stack[-1] == parent[i]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)

        if stack:
            return False
        else:
            return True