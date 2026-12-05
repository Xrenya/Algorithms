class Solution {
public:
    string resultingString(string s) {
        std::string output = "";
        for (auto chr : s) {
            if (!output.empty()) {
                int d = abs(output.back() - chr);
                if (d == 1 || d == 25) {
                    output.pop_back();
                } else {
                    output += chr;
                }
            } else {
                output += chr;
            }
        }
        return output;
    }
};
