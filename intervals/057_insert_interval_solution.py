"""
57. Insert Interval
https://leetcode.com/problems/insert-interval/

You are given a list of non-overlapping, closed intervals, where
intervals[i] = [start_i, end_i]. The intervals are sorted by start_i
in ascending order. You are also given new_interval = [start, end].

Insert new_interval and return the resulting intervals, still sorted
by start and with no overlaps. Merge any intervals that overlap,
including intervals that share an endpoint. You may return a new list
instead of modifying the input in place.

Example 1:
    Input: intervals = [[1, 3], [6, 9]], new_interval = [2, 5]
    Output: [[1, 5], [6, 9]]

Example 2:
    Input: intervals = [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]],
           new_interval = [4, 8]
    Output: [[1, 2], [3, 10], [12, 16]]
    Explanation: [4, 8] overlaps [3, 5], [6, 7], and [8, 10].

Constraints:
    0 <= len(intervals) <= 10**4
    len(intervals[i]) == 2
    0 <= start_i <= end_i <= 10**5
    intervals is sorted by start_i in ascending order.
    len(new_interval) == 2
    0 <= start <= end <= 10**5
"""


# INTERVIEW PLAN
# 1. "The input is already sorted, so I can handle left, overlap,
#     and right in one pass."
# 2. "I copy intervals whose end is strictly less than the new start."
# 3. "While the next start is at or before the current end, I merge
#     by taking the smaller start and the larger end."
# 4. "I append the merged interval, then copy the rest. Once the next
#     start is past the merged end, all later starts are too."
# Time: O(n). Auxiliary space: O(1), excluding the O(n) output.


# SOLUTION 1: Three-Phase Scan (BEST)
# Remember as: Copy left, absorb overlaps, copy right.
def insert_interval(intervals, new_interval):
    result = []
    start, end = new_interval
    i = 0
    n = len(intervals)

    while i < n and intervals[i][1] < start:
        left, right = intervals[i]
        result.append([left, right])
        i += 1

    while i < n and intervals[i][0] <= end:
        left, right = intervals[i]
        start = min(start, left)
        end = max(end, right)
        i += 1

    result.append([start, end])

    while i < n:
        left, right = intervals[i]
        result.append([left, right])
        i += 1

    return result


# SOLUTION 2: Sort + Merge (easy to remember)
# Remember as: Add it, sort by start, then merge with the last result.
# Time: O(n log n) general sorting bound; Python's adaptive sort runs
# in O(n) here because the input is a sorted prefix plus one item.
# Auxiliary space: O(n) for the sorted list, excluding the output.
def insert_interval_sort_merge(intervals, new_interval):
    ordered = sorted([*intervals, new_interval], key=lambda interval: interval[0])
    result = []

    for start, end in ordered:
        if not result or start > result[-1][1]:
            result.append([start, end])
        else:
            result[-1][1] = max(result[-1][1], end)

    return result


test_cases = [
    ([[1, 3], [6, 9]], [2, 5], [[1, 5], [6, 9]]),
    (
        [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]],
        [4, 8],
        [[1, 2], [3, 10], [12, 16]],
    ),
    ([], [5, 7], [[5, 7]]),
    ([[4, 6], [8, 10]], [0, 2], [[0, 2], [4, 6], [8, 10]]),
    ([[1, 2], [4, 6]], [8, 9], [[1, 2], [4, 6], [8, 9]]),
    ([[1, 10]], [3, 5], [[1, 10]]),
    ([[1, 3], [5, 7]], [3, 5], [[1, 7]]),
    ([[1, 2], [4, 5]], [3, 3], [[1, 2], [3, 3], [4, 5]]),
]

for function_name in (insert_interval, insert_interval_sort_merge):
    print(f"\n{function_name.__name__}")
    for i, (intervals, new_interval, expected) in enumerate(test_cases, 1):
        result = function_name(intervals, new_interval)
        if result == expected:
            print(f"✅ Test {i} passed")
        else:
            print(f"❌ Test {i} FAILED: got {result}, expected {expected}")