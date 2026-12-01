class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        """
        Backtracking problem, hence, use DFS and perform the following in order:
        -> Choose available options -> explore and move forward to make next decisions
        -> Prune if current path violates any problem constraints -> Backtrack once a path
        finishes.
        """
        res = []

        def dfs(i: int, cur: List[int], total: int):
            if total == target:
                # Backtrack as we have found a combination sum.
                res.append(cur.copy())
                return

            if i >= len(nums) or total > target:
                # Prune this path as we have reached total num in nums
                # or total has exceed constraints.
                return

            # Include nums[i]
            cur.append(nums[i])
            dfs(i, cur, total + nums[i])

            # Skip nums[i]
            cur.pop()
            dfs(i + 1, cur, total)  # nums[i] was not added to total

        dfs(0, [], 0)
        return res
