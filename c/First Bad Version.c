#include <stdio.h>
#include <stdbool.h>

// The API isBadVersion is defined for you.
// bool isBadVersion(int version);

int firstBadVersion(int n);

// Mock: which version is the first bad one (set per test case)
static int g_bad = 1;

bool isBadVersion(int version) {
    return version >= g_bad;
}

// Test cases
int main() {
    // case 1: n = 5, bad = 4, expected output: 4
    g_bad = 4;
    int n1 = 5;
    printf("Result of test case 1: %d\n", firstBadVersion(n1)); // Expected: 4

    // case 2: n = 1, bad = 1, expected output: 1
    g_bad = 1;
    int n2 = 1;
    printf("Result of test case 2: %d\n", firstBadVersion(n2)); // Expected: 1

    // case 3: n = 2147483647, bad = 2147483647, expected output: 2147483647
    g_bad = 2147483647;
    int n3 = 2147483647;
    printf("Result of test case 3: %d\n", firstBadVersion(n3)); // Expected: 2147483647

    return 0;
}

int firstBadVersion(int n) {
    int left = 1, right = n;

    while (left < right) {
        int mid = left + (right - left) / 2;
        if (isBadVersion(mid))
            right = mid;
        else
            left = mid + 1;
    }

    return left;
}
