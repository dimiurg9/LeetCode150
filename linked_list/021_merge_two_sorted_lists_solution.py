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

# =====================================================================
# INTERVIEW PLAN
# =====================================================================
# 1. Clarify: Can either list be empty? (Yes.) Duplicates? (Yes.)
#    Should I reuse the existing nodes or make new ones? (Reuse/splice.)
# 2. Idea: both lists are already sorted, so I only compare the two
#    heads. I attach the smaller one and move that pointer forward.
# 3. I'll use a DUMMY node so I don't need a special case for the head.
# 4. Loop while both lists have nodes: attach the smaller one, advance.
# 5. When one list runs out, attach the rest of the other list. It is
#    already sorted.
# 6. Return dummy.next.
# 7. Edge cases: both empty, one empty, duplicates, uneven lengths.
#
# Time:  O(n + m), each node is visited once
# Space: O(1) iterative (only pointers change); O(n + m) recursive (call stack)
# =====================================================================


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build_list(values):
    dummy = ListNode()
    cur = dummy
    for v in values:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


# ---------------------------------------------------------------------
# SOLUTION 1: Iterative with Dummy Node (BEST)
# Remember as: "Dummy head, attach the smaller node, glue on the leftovers."
# Time: O(n + m) | Space: O(1)
# ---------------------------------------------------------------------
def merge_two_lists(list1, list2):
    dummy = ListNode()
    tail = dummy

    while list1 and list2:
        if list1.val <= list2.val:
            tail.next = list1
            list1 = list1.next
        else:
            tail.next = list2
            list2 = list2.next
        tail = tail.next

    tail.next = list1 if list1 else list2
    return dummy.next


# ---------------------------------------------------------------------
# SOLUTION 2: Recursive (easy to remember)
# Remember as: "The smaller head wins and points to the merge of the rest."
# Time: O(n + m) | Space: O(n + m) recursion stack
# ---------------------------------------------------------------------
def merge_two_lists_recursive(list1, list2):
    if not list1:
        return list2
    if not list2:
        return list1
    if list1.val <= list2.val:
        list1.next = merge_two_lists_recursive(list1.next, list2)
        return list1
    list2.next = merge_two_lists_recursive(list1, list2.next)
    return list2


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

# To test Solution 2, swap in merge_two_lists_recursive:
for i, (l1, l2, expected) in enumerate(test_cases, 1):
    result = to_list(merge_two_lists_recursive(build_list(l1), build_list(l2)))
    if result == expected:
        print(f"✅ Test {i} passed (recursive)")
    else:
        print(f"❌ Test {i} FAILED (recursive): got {result}, expected {expected}")