class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        while x<100:
            if x<70:
                time_need=fastRate
            else:
                time_need=slowRate
            if t>=time_need:
                t=t-time_need
                x=x+1
            else:
                break

        return x

        