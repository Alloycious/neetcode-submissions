class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        """
        The count of characters in s must be within string t.
        We can use recursion to solve for this.
        """

        def recurse(i: int, j: int):
            """
            i: index of string s
            j: index of string t

            Move index i when s[i] == t[j].
            Move index j when s[i] != or == t[j]; basically irregardless of the value to s[i] and t[j].
            """
            # Breaking case where subseqence is found.
            if i == len(s):
                return True

            # Breaking case where subsequence is not found after 
            # reaching end of string t.
            if j == len(t):
                return False

            # Recurse both pointers as we potentially have a subsequence.
            if s[i] == t[j]:
                return recurse(i + 1, j + 1)

            # Move index j only as there's no subsequence.
            return recurse(i, j + 1)

        return recurse(0, 0)
