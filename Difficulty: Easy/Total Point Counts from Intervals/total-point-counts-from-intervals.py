class Solution:
    def pointCounts(self, n: int, intervals: list[list[int]]) -> list[int]:
        # Create difference array of size n+1 to handle r+1 boundary
        diff = [0] * (n + 1)

        # Apply difference array updates
        for l, r, count in intervals:
            diff[l] += count
            if r + 1 < n:
                diff[r + 1] -= count

        # Compute prefix sum to get final counts
        result = [0] * n
        running = 0
        for i in range(n):
            running += diff[i]
            result[i] = running

        return result