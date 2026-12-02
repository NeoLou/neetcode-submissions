class Solution {
public:
    bool isPalindrome(string s) {
        int j = s.length() - 1;
        for (int i = 0; i < s.length(); i++) {
            if (i >= j) {
                return true;
            }
            if (isalnum(s[i])) {
                while (!isalnum(s[j])) {
                    j--;
                }
                if (tolower(s[i]) != tolower(s[j]))
                    return false;
                j--;    
            }
            else {
                continue;
            }
        }
        return false;
    }
};
