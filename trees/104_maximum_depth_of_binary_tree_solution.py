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

from collections import deque
from dataclasses import dataclass
from typing import Optional


@dataclass
class TreeNode:
    val: int = 0
    left: Optional["TreeNode"] = None
    right: Optional["TreeNode"] = None


# INTERVIEW PLAN
# 1. "Depth counts nodes: an empty tree has depth 0; a leaf has depth 1."
# 2. "I must inspect every node because any branch could be the deepest."
# 3. "I'll use iterative DFS with a stack of (node, depth) pairs."
# 4. "The root starts at depth 1. Each child has its parent's depth + 1."
# 5. "Whenever I pop a node, I update the greatest depth seen."
# 6. "Iteration avoids Python's recursion limit on a 10,000-node chain."
# 7. "An alternative is BFS: process one complete level and count it."
#
# Let n = number of nodes, h = tree height, w = maximum level width.
# DFS: Time O(n), auxiliary Space O(h), worst-case O(n).
# BFS: Time O(n), auxiliary Space O(w), worst-case O(n).


# SOLUTION 1: Iterative DFS (BEST)
# Remember as: "Stack (node, depth); keep the deepest."
# Practical default: no recursion limit, and O(h) auxiliary space.
def max_depth(root: Optional[TreeNode]) -> int:
    if root is None:
        return 0

    stack = [(root, 1)]
    deepest = 0

    while stack:
        node, depth = stack.pop()
        deepest = max(deepest, depth)

        if node.left is not None:
            stack.append((node.left, depth + 1))

        if node.right is not None:
            stack.append((node.right, depth + 1))

    return deepest


# SOLUTION 2: BFS Level Counting (easy to remember)
# Remember as: "One complete level = one more depth."
def max_depth_bfs(root: Optional[TreeNode]) -> int:
    if root is None:
        return 0

    queue = deque([root])
    depth = 0

    while queue:
        # Capture the current level's size before adding its children.
        level_size = len(queue)

        for _ in range(level_size):
            node = queue.popleft()

            if node.left is not None:
                queue.append(node.left)

            if node.right is not None:
                queue.append(node.right)

        depth += 1

    return depth


# Tests run Solution 1 by default.
# To run these same tests against Solution 2, uncomment the next line:
# max_depth = max_depth_bfs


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