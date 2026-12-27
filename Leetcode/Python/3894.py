class Solution:
    def trafficSignal(self, timer: int) -> str:
        timer %= 1000
        if timer == 0:
            return "Green"
        elif timer == 30:
            return "Orange"
        elif 30 < timer <= 90:
            return "Red"
        return "Invalid"
