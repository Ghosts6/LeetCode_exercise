from typing import List


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # Precompute predecessor bitmask for each node.
        # pred_mask[v] has bit u set if there's an edge u -> v.
        pred_mask = [0] * n
        for u, v in edges:
            pred_mask[v] |= 1 << u

        full = (1 << n) - 1
        dp = {0: 0}

        for pos in range(1, n + 1):
            new_dp = {}
            for mask, cur_profit in dp.items():
                remaining = full ^ mask
                while remaining:
                    lowest = remaining & -remaining
                    v = lowest.bit_length() - 1
                    remaining ^= lowest
                    if pred_mask[v] & ~mask:
                        continue
                    new_mask = mask | lowest
                    new_profit = cur_profit + score[v] * pos
                    if new_mask not in new_dp or new_dp[new_mask] < new_profit:
                        new_dp[new_mask] = new_profit
            dp = new_dp

        return dp.get(full, 0)


if __name__ == "__main__":
    sol = Solution()

    # Example 1
    assert sol.maxProfit(2, [[0, 1]], [2, 3]) == 8

    # Example 2
    assert sol.maxProfit(3, [[0, 1], [0, 2]], [1, 6, 3]) == 25

    # Edge case: single node
    assert sol.maxProfit(1, [], [5]) == 5

    # Linear chain: 0 -> 1 -> 2, scores [1, 2, 3]
    # Only valid order: [0, 1, 2] => 1*1 + 2*2 + 3*3 = 14
    assert sol.maxProfit(3, [[0, 1], [1, 2]], [1, 2, 3]) == 14

    # Diamond: 0 -> 1, 0 -> 2, 1 -> 3, 2 -> 3
    # Valid orders: [0,1,2,3] or [0,2,1,3]
    # [0,1,2,3]: 1*1 + 2*2 + 3*3 + 4*4 = 30
    # [0,2,1,3]: 1*1 + 3*2 + 2*3 + 4*4 = 29
    assert sol.maxProfit(4, [[0, 1], [0, 2], [1, 3], [2, 3]], [1, 2, 3, 4]) == 30

    print("All tests passed.")
