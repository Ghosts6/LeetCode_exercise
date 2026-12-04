class Solution:
    def minimumChanges(self, s: str, k: int) -> int:
        """
        Return the minimum number of letter changes needed to partition s
        into k substrings such that every substring is a semi-palindrome.

        A string is a semi-palindrome if, for some proper divisor d (1 <= d < L)
        of its length L, every group formed by the positions
        r, r + d, r + 2d, ... (for r = 0..d-1) is a palindrome.

        Solution (two-phase dynamic programming):
          1. Precompute cost[i][j] = minimum changes to make s[i..j] a
             semi-palindrome. For a fixed length L and a proper divisor d,
             the d groups each have size m = L // d, and making one group a
             palindrome costs exactly one change per mismatched pair
             (t, m - 1 - t). cost[i][j] is the minimum over all proper
             divisors d of L; a single character has no proper divisor and
             thus cannot be a semi-palindrome (cost = INF).
          2. dp[t][j] = minimum changes to split s[0..j] into t parts:
             dp[t][j] = min over i of dp[t-1][i-1] + cost[i][j].

        Time complexity:  O(n^2 * D + k * n^2), where D is the number of
                          proper divisors of a length (bounded by ~18 for
                          n <= 200); each (i, L, d) triple costs O(L/2)
                          pair checks, which is negligible here.
        Space complexity: O(n^2) for the cost table plus O(k * n) for dp.
        """
        n = len(s)

        # cost[i][j]: minimum changes to make s[i..j] a semi-palindrome.
        # A string of length 1 has no proper divisor, so it can never be
        # a semi-palindrome; its cost is infinity.
        INF = float("inf")
        cost = [[INF] * n for _ in range(n)]
        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                best = INF
                for d in range(1, length):  # proper divisors of length
                    if length % d:
                        continue
                    m = length // d  # size of each group
                    changes = 0
                    for r in range(d):
                        base = i + r
                        for t in range(m // 2):
                            if s[base + t * d] != s[base + (m - 1 - t) * d]:
                                changes += 1
                    if changes < best:
                        best = changes
                cost[i][j] = best

        dp = [[INF] * n for _ in range(k + 1)]
        for j in range(n):
            dp[1][j] = cost[0][j]
        for t in range(2, k + 1):
            for j in range(t - 1, n):
                best = INF
                for i in range(t - 1, j):
                    val = dp[t - 1][i - 1] + cost[i][j]
                    if val < best:
                        best = val
                dp[t][j] = best
        return dp[k][n - 1]


def main():
    sol = Solution()

    # Example 1: s = "abcac", k = 2 -> 1
    s1, k1 = "abcac", 2
    print(f"Example 1: s = {s1!r}, k = {k1} -> "
          f"{sol.minimumChanges(s1, k1)} (expected 1)")

    # Example 2: s = "abcdef", k = 2 -> 2
    s2, k2 = "abcdef", 2
    print(f"Example 2: s = {s2!r}, k = {k2} -> "
          f"{sol.minimumChanges(s2, k2)} (expected 2)")

    # Example 3: s = "aabbaa", k = 3 -> 0
    s3, k3 = "aabbaa", 3
    print(f"Example 3: s = {s3!r}, k = {k3} -> "
          f"{sol.minimumChanges(s3, k3)} (expected 0)")

    # Failing case: s = "acba", k = 2 -> 2
    s4, k4 = "acba", 2
    print(f"Test case: s = {s4!r}, k = {k4} -> "
          f"{sol.minimumChanges(s4, k4)} (expected 2)")


if __name__ == "__main__":
    main()
