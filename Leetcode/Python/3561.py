class Solution:
    def resultingString(self, s: str) -> str:
        output = []
        for char in s:
            if not output:
                output.append(char)
            elif abs(ord(output[-1]) - ord(char)) in (1, 25):
                output.pop()
            else:
                output.append(char)
        return "".join(output)
