class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        n=sum(nums[:k])
        maxi=n
        for i in range(k,len(nums)):
            n+=nums[i]
            n-=nums[i-k]
            maxi=max(maxi,n)
        return maxi/k