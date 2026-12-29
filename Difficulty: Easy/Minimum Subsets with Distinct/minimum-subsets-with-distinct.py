class Solution:
    def minSubsets(self, arr: list[int]) -> int:
        from collections import Counter
        freq = Counter(arr)
        return max(freq.values())