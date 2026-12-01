"""
104. Maximum Depth of Binary Tree
https://leetcode.com/problems/maximum-depth-of-binary-tree/

Given the root of a binary tree, return its maximum depth.

A binary tree's maximum depth is the number of nodes along the longest
path from the root node down to the farthest leaf node.

Example 1:
    Input: root = [3,9,20,null,null,15,7]
    Output: 3

             3
            / \
           9  20
              / \
             15  7

Example 2:
    Input: root = [1,null,2]
    Output: 2

             1
              \
               2

Constraints:
    - The number of nodes in the tree is in the range [0, 10^4].
    - -100 <= Node.val <= 100
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class TreeNode:
    val: int = 0
    left: Optional["TreeNode"] = None
    right: Optional["TreeNode"] = None


def max_depth(root: Optional[TreeNode]) -> int:
    pass


# Each input is an actual tree, not a level-order list.
# Every tree has exactly one maximum-depth answer.
test_cases = [
    # Example 1: [3,9,20,null,null,15,7]
    (
        TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7))),
        3,
    ),

    # Example 2: [1,null,2]
    (TreeNode(1, None, TreeNode(2)), 2),

    # Empty tree
    (None, 0),

    # Single node: depth counts nodes, not edges
    (TreeNode(0), 1),

    # Left-only chain
    (TreeNode(1, TreeNode(2, TreeNode(3, TreeNode(4)))), 4),

    # Right-only chain
    (TreeNode(1, None, TreeNode(2, None, TreeNode(3, None, TreeNode(4)))), 4),

    # Root with two leaf children
    (TreeNode(1, TreeNode(2), TreeNode(3)), 2),

    # Unequal branch depths; repeated negative values do not affect depth
    (TreeNode(-100, TreeNode(-100, TreeNode(-100)), TreeNode(-100)), 3),
]

for i, (root, expected) in enumerate(test_cases, 1):
    result = max_depth(root)
    if result == expected:
        print(f"✅ Test {i} passed")
    else:
        print(f"❌ Test {i} FAILED: got {result}, expected {expected}")