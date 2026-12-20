class Solution:
    def longestPalindrome(self, s: str) -> str:
        res=[-1,-1]
        reslen=0
        n=len(s)
        for i in range(n):
            l=r=i
            while l>=0 and r<n and s[l]==s[r]:
                
                if (r-l+1)>reslen:
                    res=[l,r]
                    reslen = r - l + 1
                l-=1
                r+=1
            l=i
            r=i+1

            while l>=0 and r<n and s[l]==s[r]:
                if (r-l+1)>reslen:
                    res=[l,r]
                    reslen = r - l + 1
                l-=1
                r+=1
        return s[res[0]:res[1]+1]

