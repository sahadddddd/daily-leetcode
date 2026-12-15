class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        for i in nums:
            string=str(i)
            if int(string[::-1]) not in nums:
                return i
        return -1
        