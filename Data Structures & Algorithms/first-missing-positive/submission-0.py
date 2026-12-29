class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        n = len(nums)

        for i, num in enumerate(nums):
            if num <= 0:
                nums[i] = n + 1

        for num in nums:
            val = abs(num)
            if 1 <= val <= n and nums[val - 1] > 0:
                nums[val - 1] = -nums[val - 1]

        for i in range(len(nums)):
            if nums[i] > 0:
                return i + 1

        return n + 1