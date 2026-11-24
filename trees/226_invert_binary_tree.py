"""
https://leetcode.com/problems/invert-binary-tree/

226. Invert Binary Tree

Given the root of a binary tree, invert the tree, and return its root.

Example 1:
    Input: root = [4,2,7,1,3,6,9]
    Output: [4,7,2,9,6,3,1]

Example 2:
    Input: root = [2,1,3]
    Output: [2,3,1]

Example 3:
    Input: root = []
    Output: []

Constraints:
    The number of nodes in the tree is in the range [0, 100].
    -100 <= Node.val <= 100
"""
from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(values: List[Optional[int]]) -> Optional[TreeNode]:
    """Build tree from LeetCode level-order list."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def tree_to_list(root: Optional[TreeNode]) -> List[Optional[int]]:
    """Convert tree to LeetCode level-order list (trailing Nones trimmed)."""
    if not root:
        return []
    result, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)
    while result and result[-1] is None:
        result.pop()
    return result


def invert_tree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    pass


test_cases = [
    ([4, 2, 7, 1, 3, 6, 9], [4, 7, 2, 9, 6, 3, 1]),  # LeetCode example 1
    ([2, 1, 3], [2, 3, 1]),                           # LeetCode example 2
    ([], []),                                         # empty tree
    ([1], [1]),                                       # single node
    ([1, 2], [1, None, 2]),                           # only left child
    ([1, None, 2], [1, 2]),                           # only right child
    ([1, 2, None, 3], [1, None, 2, None, 3]),         # left-skewed chain
    ([-1, -2, -3], [-1, -3, -2]),                     # negative values
]

for i, (values, expected) in enumerate(test_cases, 1):
    result = tree_to_list(invert_tree(build_tree(values)))
    if result == expected:
        print(f"✅ Test {i} passed")
    else:
        print(f"❌ Test {i} FAILED: got {result}, expected {expected}")