class Solution:
    def productExceptSelf(self, arr: List[int]) -> List[int]:
        n = len(arr)
        prefProduct = [1] * n
        suffProduct = [1] * n
        res = [0] * n

        # Construct the prefProduct array
        for i in range(1, n):
            prefProduct[i] = arr[i - 1] * prefProduct[i - 1]

        # Construct the suffProduct array
        for j in range(n - 2, -1, -1):
            suffProduct[j] = arr[j + 1] * suffProduct[j + 1]

        # Construct the result array using
        # prefProduct[] and suffProduct[]
        for i in range(n):
            res[i] = prefProduct[i] * suffProduct[i]

        return res
        