class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # use bucket sort here
        # how bucket sort works
        # we should count how many of each color we have in array
        # than rebuild our array buy these counts

        counts = [0] * 3
        res = []

        for num in nums:
            counts[num] += 1

        currentIndex = 0
        for i, count in enumerate(counts):
            while count > 0:
                nums[currentIndex] = i
                currentIndex += 1
                count -= 1