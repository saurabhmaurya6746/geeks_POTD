class Solution:
    def subarrayRanges(self, arr: list[int]) -> int:
        n = len(arr)

        def sum_of_maximums():
            # Previous strictly greater
            left = [0] * n
            stack = []
            for i in range(n):
                while stack and arr[stack[-1]] <= arr[i]:
                    stack.pop()
                left[i] = stack[-1] if stack else -1
                stack.append(i)

            # Next greater or equal
            right = [0] * n
            stack = []
            for i in range(n - 1, -1, -1):
                while stack and arr[stack[-1]] < arr[i]:
                    stack.pop()
                right[i] = stack[-1] if stack else n
                stack.append(i)

            total = 0
            for i in range(n):
                total += arr[i] * (i - left[i]) * (right[i] - i)
            return total

        def sum_of_minimums():
            # Previous strictly smaller
            left = [0] * n
            stack = []
            for i in range(n):
                while stack and arr[stack[-1]] >= arr[i]:
                    stack.pop()
                left[i] = stack[-1] if stack else -1
                stack.append(i)

            # Next smaller or equal
            right = [0] * n
            stack = []
            for i in range(n - 1, -1, -1):
                while stack and arr[stack[-1]] > arr[i]:
                    stack.pop()
                right[i] = stack[-1] if stack else n
                stack.append(i)

            total = 0
            for i in range(n):
                total += arr[i] * (i - left[i]) * (right[i] - i)
            return total

        return sum_of_maximums() - sum_of_minimums()