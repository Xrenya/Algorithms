class Solution {
public:
    string replaceDigits(string s) {
        for (int i = 0; i < s.length(); ++i) {
            if (!(s[i] <= 'z' && s[i] >= 'a')) {
                s[i] = s[i - 1] + (s[i] - '0');
            }
        }
        return s;
    }
};
