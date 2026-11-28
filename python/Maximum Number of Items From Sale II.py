
from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        """Maximize purchased and free items using greedy selection of profitable purchases."""
        n = len(items)

        min_price = min(price for _, price in items)

        # Count how many items have each factor.
        freq = [0] * (n + 1)
        for factor, _ in items:
            freq[factor] += 1

        # Count divisible item types for each factor.
        divisible = [0] * (n + 1)

        for factor in range(1, n + 1):
            for multiple in range(factor, n + 1, factor):
                divisible[factor] += freq[multiple]

        # Collect profitable purchases: each can provide one free item.
        candidates = []

        for factor, price in items:
            free_capacity = divisible[factor] - 1

            if free_capacity > 0 and price <= 2 * min_price:
                candidates.append((price, free_capacity))

        # Buy the cheapest bonus-generating items first.
        candidates.sort()

        bonus_items = 0

        for price, capacity in candidates:
            count = min(capacity, budget // price)

            bonus_items += count
            budget -= count * price

        # Spend the remaining budget on the cheapest item.
        return bonus_items * 2 + budget // min_price


if __name__ == "__main__":
    sol = Solution()

    # Case 1
    items1 = [[1, 6], [2, 4], [3, 5]]
    budget1 = 19
    print(f"Result of test case 1: {sol.maximumSaleItems(items1, budget1)}")
    # Expected: 5

    # Case 2
    items2 = [[2, 8], [1, 10], [6, 6], [4, 12], [5, 20], [5, 17]]
    budget2 = 35
    print(f"Result of test case 2: {sol.maximumSaleItems(items2, budget2)}")
    # Expected: 7

