class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        index: int = 0
        output: int = 0
        n = len(hamsters)
        while index < n:
            if hamsters[index] == 'H':
                if index + 1 < n and hamsters[index + 1] == '.':
                    index += 2
                    output += 1
                elif index - 1 >= 0 and hamsters[index - 1] == '.':
                    output += 1
                else:
                    return -1

            index += 1
        return output

    def minimumBucketsV2(self, hamsters: str) -> int:
        if "HHH" in "H" + hamsters + "H":
            return -1
        return hamsters.count("H") - hamsters.count("H.H")
