# Pushed: 2026-11-27 18:21:08 UTC
# Difficulty: Easy
# Runtime: 1 ms
# Memory: 19.2 MB

class Solution:
    def mySqrt(self, x: int) -> int:
        if x == 0:
            return 0

        left, right = 1, x
        first_true_index = -1

        while left <= right:
            mid = (left + right) // 2
            # Feasible: mid * mid > x 
            if mid > x // mid:
                first_true_index = mid
                right = mid - 1
            else:
                left = mid + 1

        # If first_true_index is -1, no value has mid * mid > x
        # This happens when x <= 1, return x
        if first_true_index == -1:
            return x
        return first_true_index - 1
