class Solution:
    def minLights(self, lights: list[int]) -> int:
        n: int = len(lights)
        diff: List[int] = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1
                
        diff[n] += 1


        is_lit: int = 0
        seq_len: int = 0
        output: int = 0
        for d in diff:
            is_lit += d

            if is_lit > 0:
                output += (seq_len + 2) // 3
                seq_len = 0
            else:
                seq_len += 1

        return output
