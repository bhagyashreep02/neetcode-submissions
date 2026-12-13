class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res={}
        result=[]
        for i in nums:
            if i in res:
                res[i]+=1
            else:
                res[i]=1
        sorted_res = sorted(res.items(),
                            key=lambda x: x[1],
                            reverse=True)

        for i in range(k):
            result.append(sorted_res[i][0])
        return result

        