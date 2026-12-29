class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 1:
            return n

        left = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        best = 1
        for i in range(n):
            if i == 0:
                best = max(best, right[1] + 1)
            elif i == n - 1:
                best = max(best, left[n - 2] + 1)
            elif nums[i - 1] <= nums[i + 1]:
                best = max(best, left[i - 1] + 1 + right[i + 1])
            else:
                best = max(best, max(left[i - 1], right[i + 1]) + 1)

        return best


# Test cases
if __name__ == "__main__":
    sol = Solution()

    # case 1
    nums = [1, 2, 3, 1, 2]
    print(f"Result of test case 1 : {sol.longestSubarray(nums)}")  # Expected: 4

    # case 2
    nums2 = [2, 2, 2, 2, 2]
    print(f"Result of test case 2 : {sol.longestSubarray(nums2)}")  # Expected: 5

    # case 3
    nums3 = [3, 2, 1]
    print(f"Result of test case 3 : {sol.longestSubarray(nums3)}")  # Expected: 2

    # case 4
    nums4 = [1, 2, 3]
    print(f"Result of test case 4 : {sol.longestSubarray(nums4)}")  # Expected: 3

    # case 5
    nums5 = [5, 4, 3, 2, 1]
    print(f"Result of test case 5 : {sol.longestSubarray(nums5)}")  # Expected: 2

    # case 6
    nums6 = []
    print(f"Result of test case 6 : {sol.longestSubarray(nums6)}")  # Expected: 0