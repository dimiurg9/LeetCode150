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


def insert_interval(intervals, new_interval):
    pass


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

for i, (intervals, new_interval, expected) in enumerate(test_cases, 1):
    result = insert_interval(intervals, new_interval)
    if result == expected:
        print(f"✅ Test {i} passed")
    else:
        print(f"❌ Test {i} FAILED: got {result}, expected {expected}")