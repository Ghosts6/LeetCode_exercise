class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        """O(n + m) time, O(n) space.

        pre[i] = greedy left-to-right match end index for s[:i] in t (m+1 = impossible)
        suf[i] = greedy right-to-left match start index for s[i:] in t (m+1 = impossible)

        Replacing s[i] with t[j] works iff there is a j with s[:i] matched in t[:j]
        and s[i+1:] matched in t[j+1:], i.e. pre[i] <= j < suf[i+1]. Such a j exists
        exactly when pre[i] < suf[i+1] and s[i+1:] is matchable at all.
        """
        n, m = len(s), len(t)
        if n > m:
            return False

        INF = m + 1

        # Greedy prefix matching: pre[i] is the smallest possible end position,
        # which maximizes flexibility for the rest of the match.
        pre = [INF] * (n + 1)
        pre[0] = 0
        j = 0
        for i in range(n):
            if pre[i] == INF:
                break
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break  # s[i] cannot be matched in remaining t
            pre[i + 1] = j + 1
            j += 1

        # Case 1: no replacement needed.
        if pre[n] <= m:
            return True

        # Greedy suffix matching from the right: suf[i] is the smallest
        # possible start position, maximizing flexibility for the prefix.
        suf = [INF] * (n + 1)
        suf[n] = m
        j = m
        for i in range(n - 1, -1, -1):
            j -= 1
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break  # s[i:] cannot be matched
            suf[i] = j

        # Case 2: replace s[i] with t[j] for some j in [pre[i], suf[i+1]).
        for i in range(n):
            if suf[i + 1] <= m and pre[i] < suf[i + 1]:
                return True

        return False

# Test cases
if __name__ == "__main__":
    sol = Solution()

    # case 1
    s1 = "abc"
    t1 = "ahbgdc"
    print(f"Result of test case 1 : {sol.canMakeSubsequence(s1, t1)}")  # Expected: True

    # case 2
    s2 = "axc"
    t2 = "ahbgdc"
    print(f"Result of test case 2 : {sol.canMakeSubsequence(s2, t2)}")  # Expected: True

    # case 3
    s3 = "abcd"
    t3 = "abc"
    print(f"Result of test case 3 : {sol.canMakeSubsequence(s3, t3)}")  # Expected: False

    # case 4
    s4 = "abc"
    t4 = "def"
    print(f"Result of test case 4 : {sol.canMakeSubsequence(s4, t4)}")  # Expected: False

    # case 5
    s5 = "ws"
    t5 = "xwxt"
    print(f"Result of test case 5 : {sol.canMakeSubsequence(s5, t5)}")  # Expected: True

    # case 6 (failing case)
    s6 = "plane"
    t6 = "apple"
    print(f"Result of test case 6 : {sol.canMakeSubsequence(s6, t6)}")  # Expected: False
