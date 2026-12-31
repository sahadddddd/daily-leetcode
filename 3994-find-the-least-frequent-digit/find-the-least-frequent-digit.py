class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        freq={}
        for i in str(n):
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        smallest=min(freq.values())
        for i in sorted (freq):
            if freq[i]==smallest:
                return int(i)