class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        n = len(nums)
        start = 0

        for i in range(1, n):
            if nums[start] != nums[i]:
                nums[start + 1] = nums[i]
                start += 1
        return (start + 1)