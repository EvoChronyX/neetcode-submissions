class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        freq = {}
        freq2 = {}

        for r in s:
            freq[r] = freq.get(r,0) + 1

        for l in t:
            freq2[l] = freq2.get(l,0) + 1

        return freq == freq2
        