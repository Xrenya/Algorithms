class Solution:
    def replaceDigits(self, s: str) -> str:
        output = list(s)
        for i in range(len(output)):
            if s[i].isdigit():
                output[i] = chr(ord(output[i - 1]) + (ord(s[i]) - ord('0')))
        return "".join(output)
