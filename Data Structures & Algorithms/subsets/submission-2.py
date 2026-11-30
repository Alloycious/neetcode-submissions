class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        """
        Classic backtracking problem which is broken down into four part:
        1. Choose — pick one available option of the next recursion.
        2. Explore — recursively move forward and make decisions based on the next state.
        3. Prune — if the current path violates any problem constraints, stop exploring that branch to immediately save time.
        4. Undo (backtrack) — once a branch reaches its target, backtrack to the original function call and return the result.

        At every number, we need to include or exclude it, thus forming a decision tree.
        - Add current number -> explore further
        - Remove it -> explore without it
        Whenever we reach the end of the array, the current list represents 
        one complete subset, so we store it.
        """
        res = []  # final list of all subsets
        subset = []  # current subset being built
        
        def dfs(i):
            # Breaking case after reaching end of nums
            if i >= len(nums):
                res.append(subset.copy())
                return
            
            # Decision 1: Include nums[i]
            subset.append(nums[i])
            dfs(i + 1)

            # Decision 2: Skip nums[i]
            subset.pop()  # Pop the element that was just appened in the same function call.
            dfs(i + 1)

        dfs(0)
        return res