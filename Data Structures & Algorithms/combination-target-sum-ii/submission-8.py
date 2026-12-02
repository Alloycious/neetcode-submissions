class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        """
        Classic backtracking problem, therefore, we must do the following:
        1. Choose between a number of options, i.e. making a decision
        2. Recurse after making that decision down a path (usually with dfs).
        3. Prune any paths that violate our given constraints.
            3.1 Combinations have to be unique.
            3.2 Combinations have to be chosen at most once.
        4. Leaf node is reached with results; backtrack with results to root.
        5. Return the results.
        """
        res = []

        # By sorting, we ensure we optimize our path towards target.
        # Larger numbers are at the back of the sorted candidates list,
        # therefore, we'll be more unlikely to traverse the whole list since
        # numbers > target is likely to exist. Skip c
        # 
        # See constraints; 1 <= target <= 30 and 1 <= candidates[i] <= 50,
        # by sorting, we skip however many candidates[i] that are within 30 to 50.
        candidates.sort()

        def dfs(i: int, path: List[int], total: int):
            if total == target:
                res.append(path.copy())
                return

            for j in range(i, len(candidates)):
                if j > i and candidates[j] == candidates[j - 1]:
                    # Skip all duplicates after i.
                    continue

                if total + candidates[j] > target:
                    # Prune paths that violate the problem constraint early.
                    break

                # Choice 1: Include candidates[i] in the current decision path.
                path.append(candidates[j])
                dfs(j + 1, path, total + candidates[j])

                # Choice 2: Skip candidates[i] in the current decision path.
                path.pop()  # Un-choose candidates[i] and backtrack.

        dfs(0, [], 0)
        return res     
