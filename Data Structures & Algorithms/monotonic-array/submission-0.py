class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        n = len(nums)
        if nums[0] <= nums[-1]:
            # Increasing
            for i in range(1, n):
                if nums[i] < nums[i - 1]:
                    # Increasing monotonic constraint violated
                    return False
            return True
        else:
            # Decreasing
            for i in range(1, n):
                if nums[i] > nums[i - 1]:
                    # Decreasing monotonic constraint violated
                    return False
            return True
