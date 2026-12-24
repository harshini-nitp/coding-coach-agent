# Sliding Window Pattern
Use Sliding Window when dealing with contiguous subarrays or substrings and optimizing from O(N^2) to O(N).
Common mistake: Forgetting to shrink the left pointer inside a `while` loop when the window constraint is violated.
Hint template: Ask the candidate what condition makes the current window invalid and how moving the left pointer restores validity.

# Two Pointers Pattern
Use Two Pointers on sorted arrays or linked lists to find pairs, triplets, or reverse sequences in O(N) time and O(1) space.
Common mistake: Off-by-one errors in `left < right` vs `left <= right`, or failing to skip duplicate elements in 3Sum.
Hint template: Check whether the array is sorted and how comparing values at both ends lets you eliminate half the search space.

# Dynamic Programming (1D/2D)
Use DP when a problem has overlapping subproblems and optimal substructure (e.g., min/max cost, number of ways).
Common mistake: Missing base cases (index 0 or negative indices) or using O(N^2) space when only the previous row is needed.
Hint template: Define what `dp[i]` represents in plain English before writing the recurrence transition.
