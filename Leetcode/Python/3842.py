class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        mapping = {}
        for b in bulbs:
            if b not in mapping:
                mapping[b] = b
            else:
                mapping.pop(b)

        return sorted(mapping.values())
