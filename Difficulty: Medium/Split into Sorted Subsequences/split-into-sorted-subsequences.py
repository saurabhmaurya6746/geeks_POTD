class Solution:
    def minDecreasingSub(self, arr):
        import bisect

        # tails[i] = last element of the i-th decreasing subsequence
        # We keep tails in increasing order
        tails = []

        for x in arr:
            # Find first position where tails[pos] <= x
            # (can't append x to a subsequence ending with value <= x)
            pos = bisect.bisect_right(tails, x)

            if pos == len(tails):
                # No subsequence can be extended; start a new one
                tails.append(x)
            else:
                # Replace the tail with x (x is smaller, better for future)
                tails[pos] = x

        return len(tails)