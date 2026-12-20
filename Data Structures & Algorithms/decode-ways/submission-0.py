class Solution:
    def numDecodings(self, s: str) -> int:
        n=len(s)
        dp=[-1]*(n+1)
        dp[n]=1

        def foo(i):
            if i>n:
                return 0

            if dp[i]!=-1:
                return dp[i]
            
            res=0
            if int(s[i])>0:
                res+=foo(i+1)
            if i<n-1 and 10<=int(s[i:i+2])<=26:
                res+=foo(i+2)
            dp[i]=res
            return res
        return foo(0)