class Solution:
    def isPalindrome(self, s: str) -> bool:
        st = []

        for i in s:
            if i.isalnum():
                st.append(i)

        st_new = ''.join(st).lower()

        return st_new == st_new[::-1]