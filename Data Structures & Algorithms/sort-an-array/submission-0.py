class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def merge(left: int, middle: int, right: int) -> None:
            leftHalf = nums[left:middle+1]
            rightHalf = nums[middle+1:right+1]
            currentIndex = left
            leftHalfIndex = 0
            rightHalfIndex = 0

            while leftHalfIndex < len(leftHalf) and rightHalfIndex < len(rightHalf):
                if leftHalf[leftHalfIndex] <= rightHalf[rightHalfIndex]:
                    nums[currentIndex] = leftHalf[leftHalfIndex]
                    leftHalfIndex += 1
                else:
                    nums[currentIndex] = rightHalf[rightHalfIndex]
                    rightHalfIndex += 1
                currentIndex +=1

            while leftHalfIndex < len(leftHalf):
                nums[currentIndex] = leftHalf[leftHalfIndex]
                leftHalfIndex += 1
                currentIndex += 1

            while rightHalfIndex < len(rightHalf):
                nums[currentIndex] = rightHalf[rightHalfIndex]
                rightHalfIndex += 1
                currentIndex += 1

        def mergeSort(left: int, right: int) -> None:
            if left >= right:
                return

            middle = left + (right - left) // 2
            mergeSort(left, middle)
            mergeSort(middle + 1, right)
            merge(left, middle, right)

        mergeSort(0, len(nums) - 1)
        return nums
