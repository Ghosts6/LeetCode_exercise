#include <iostream>
#include <string>

class Solution {
public:
    int firstMatchingIndex(std::string s) {
        int n = s.length();
        for (int i = 0; i <= n / 2; i++) {
            if (s[i] == s[n - i - 1]) {
                return i;
            }
        }
        return -1;
    }
};

int main() {
    Solution sol;

    std::cout << "Example 1: " << sol.firstMatchingIndex("abcacbd") << std::endl;
    std::cout << "Expected: 1" << std::endl << std::endl;

    std::cout << "Example 2: " << sol.firstMatchingIndex("abc") << std::endl;
    std::cout << "Expected: 1" << std::endl << std::endl;

    std::cout << "Example 3: " << sol.firstMatchingIndex("abcdab") << std::endl;
    std::cout << "Expected: -1" << std::endl << std::endl;

    return 0;
}
