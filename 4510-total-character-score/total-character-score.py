class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        score=0
        for i in range (len(chars)):
            count=word.count(chars[i])
            score += min(count,limits[i])
        return score