class Solution(object):
    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        k = k % len(nums)
        nums.reverse()
        s = 0
        l = k-1
        while s<l:
            nums[s] = nums[s] ^ nums[l]
            nums[l] = nums[s] ^ nums[l]
            nums[s] = nums[s] ^ nums[l]
            s+=1
            l-=1
        s = k
        l = len(nums) - 1
        while s<l:
            nums[s] = nums[s] ^ nums[l]
            nums[l] = nums[s] ^ nums[l]
            nums[s] = nums[s] ^ nums[l]
            s+=1
            l-=1
        return nums