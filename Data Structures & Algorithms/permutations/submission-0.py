class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        """
        Classic backtracking problem where we need to run dfs into the nums list. 
        Note that the order to permutation matters.

        Backtracking would mean the following:
        1. Pick from available options.
            - Pick a number that has not been used yet.
            - Add it to the current permutation.
        2. Recurse forward on decision path on selected options.
            - Continues building the current permutation list.
        3. Prune path if it violates constraints.
            - When full permutation length is reached, save the permutation to res.
        4. Backtrack and return with the results.
            - Then undo the last choice (backtrack) and try a different number.

        Use an array to mark which elements are already used, ensuring each number 
        appears only once per permutation.
        """

        res = []

        def dfs(perm: List[int], nums: List[int], pick: List[bool]):
            if len(perm) == len(nums):
                res.append(perm.copy())
                return

            for i in range(len(nums)):
                if not pick[i]:
                    # Choice 1: pick the number and add it to the current permutation
                    perm.append(nums[i])
                    pick[i] = True
                    dfs(perm, nums, pick)

                    # Choice 2: skip the current permutation
                    perm.pop()  # Backtrack
                    pick[i] = False
                else:
                    continue


        dfs([], nums, [False] * len(nums))
        return res