// Problem (LeetCode 344, Easy): Reverse String
// Reverse a vector of characters in place, using no extra vector.
// Example: {'h','e','l','l','o'} -> {'o','l','l','e','h'}
//
// Approach: two pointers, one at each end. Swap, then move both inward
// until they meet.
// Time O(n), Space O(1)

#include <iostream>
#include <vector>
using namespace std;

class Solution {
public:
    void reverseString(vector<char>& s) {
        int left = 0;
        int right = s.size() - 1;

        while (left < right) {
            swap(s[left], s[right]);

            left++;
            right--;
        }
    }
};

int main() {
    vector<char> s = {'h', 'e', 'l', 'l', 'o'};
    Solution().reverseString(s);

    for (char c : s) {
        cout << c;
    }
    cout << endl;   // prints: olleh
    return 0;
}
