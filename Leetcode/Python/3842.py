class Solution:
    def toggleLightBulbsMask(self, bulbs: list[int]) -> list[int]:
        mask = 0
        for b in bulbs:
            mask ^= (1 << (b - 1))

        output = []
        index = 1
        while mask:
            valid = mask & 1
            if valid:
                output.append(index)
            mask >>= 1
            index += 1
        return output
        
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        mapping = {}
        for b in bulbs:
            if b not in mapping:
                mapping[b] = b
            else:
                mapping.pop(b)

        return sorted(mapping.values())
