"""
https://leetcode.com/problems/merge-two-sorted-lists/

21. Merge Two Sorted Lists (Easy)

You are given the heads of two sorted linked lists list1 and list2.

Merge the two lists into one sorted list. The list should be made by
splicing together the nodes of the first two lists.

Return the head of the merged linked list.

Example 1:
    Input: list1 = [1,2,4], list2 = [1,3,4]
    Output: [1,1,2,3,4,4]

Example 2:
    Input: list1 = [], list2 = []
    Output: []

Example 3:
    Input: list1 = [], list2 = [0]
    Output: [0]

Constraints:
    - The number of nodes in both lists is in the range [0, 50].
    - -100 <= Node.val <= 100
    - Both list1 and list2 are sorted in non-decreasing order.
"""


# Usually GIVEN in the interview (but be able to write it in 10 sec)
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# ---------------------------------------------------------------------
# STEP 1: Walk a linked list -> Python list
# Hint: while head: ... head = head.next
# ---------------------------------------------------------------------
def to_list(head):
    pass


# ---------------------------------------------------------------------
# STEP 2: Python list -> linked list
# Hint: dummy = ListNode(); tail = dummy; ... return dummy.next
# ---------------------------------------------------------------------
def build_list(values):
    pass


# ---------------------------------------------------------------------
# STEP 3: The actual problem
# ---------------------------------------------------------------------
def merge_two_lists(list1, list2):
    pass


# ===================== STEP 1 TESTS: to_list =====================
# Nodes are built by hand, so this test does not depend on build_list
print("--- to_list ---")
to_list_cases = [
    (None, []),
    (ListNode(7), [7]),
    (ListNode(1, ListNode(2, ListNode(3))), [1, 2, 3]),
]
for i, (head, expected) in enumerate(to_list_cases, 1):
    result = to_list(head)
    if result == expected:
        print(f"✅ Test {i} passed")
    else:
        print(f"❌ Test {i} FAILED: got {result}, expected {expected}")

# ===================== STEP 2 TESTS: build_list (round trip) =====================
print("--- build_list ---")
build_cases = [
    ([], []),
    ([5], [5]),
    ([1, 2, 3], [1, 2, 3]),
]
for i, (values, expected) in enumerate(build_cases, 1):
    result = to_list(build_list(values))
    if result == expected:
        print(f"✅ Test {i} passed")
    else:
        print(f"❌ Test {i} FAILED: got {result}, expected {expected}")

# ===================== STEP 3 TESTS: merge_two_lists =====================
print("--- merge_two_lists ---")
test_cases = [
    ([1, 2, 4], [1, 3, 4], [1, 1, 2, 3, 4, 4]),   # LeetCode example 1
    ([], [], []),                                 # LeetCode example 2
    ([], [0], [0]),                               # LeetCode example 3
    ([5], [], [5]),                               # second list empty
    ([1, 2, 3], [4, 5, 6], [1, 2, 3, 4, 5, 6]),   # no overlap
    ([2, 2], [2], [2, 2, 2]),                     # all duplicates
    ([-100, 0, 100], [-50, 50], [-100, -50, 0, 50, 100]),  # negatives, value bounds
    ([1, 3, 5, 7], [2], [1, 2, 3, 5, 7]),         # uneven lengths
]

for i, (l1, l2, expected) in enumerate(test_cases, 1):
    result = to_list(merge_two_lists(build_list(l1), build_list(l2)))
    if result == expected:
        print(f"✅ Test {i} passed")
    else:
        print(f"❌ Test {i} FAILED: got {result}, expected {expected}")