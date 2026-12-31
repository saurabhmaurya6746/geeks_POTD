from collections import deque

class Solution:
    def rotation(self, n: int) -> list[int]:
        dq = deque([n])

        for k in range(n - 1, 0, -1):
            dq.appendleft(k)  # insert k at front
            # rotate backwards by k positions (right rotate by k)
            # right rotate by k = left rotate by (len - k % len)
            m = len(dq)
            shift = k % m
            if shift:
                dq.rotate(shift)  # deque.rotate(+x) rotates right by x

        return list(dq)
        