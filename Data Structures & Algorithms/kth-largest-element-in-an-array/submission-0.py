class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        import heapq        
        heapq.heapify_max(nums)

        i = 0
        while i < k:
            res = heapq.heappop_max(nums)
            i += 1 

        return res
