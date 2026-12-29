class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        """O(n) time, O(1) extra space excluding the output array."""
        n = len(nums)
        result = [1] * n

        # Prefix products
        for i in range(1, n):
            result[i] = result[i - 1] * nums[i - 1]

        # Suffix products accumulated into result
        suffix = 1
        for i in range(n - 1, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]

        return result


# Test cases
if __name__ == "__main__":
    sol = Solution()

    # case 1
    print(f"Result of test case 1 : {sol.productExceptSelf([1, 2, 3, 4])}")  # Expected: [24, 12, 8, 6]

    # case 2
    print(f"Result of test case 2 : {sol.productExceptSelf([-1, 1, 0, -3, 3])}")  # Expected: [0, 0, 9, 0, 0]

    # case 3
    print(f"Result of test case 3 : {sol.productExceptSelf([0, 2, 0, 4])}")  # Expected: [0, 0, 0, 0]

    # case 4
    print(f"Result of test case 4 : {sol.productExceptSelf([2, 3])}")  # Expected: [3, 2]
