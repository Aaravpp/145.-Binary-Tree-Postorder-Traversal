Intuition:

In postorder traversal, nodes are visited in the order:
Left → Right → Root
For every node, first traverse the left subtree, then the right subtree, and finally store the current node value.
Recursion is a natural fit because each subtree follows the same traversal process.

Approach:

Create an empty list ans to store the traversal result.
Define a recursive helper function traversal(curr):
If the current node is None, return.
Recursively traverse the left subtree.
Recursively traverse the right subtree.
Append the current node value to ans.
Call the helper function with root.
Return the final ans list.

Complexity:

Time complexity:
O(n) because each node is visited exactly once.

Space complexity:
O(h) for recursion stack space, where h is the height of the tree.
Worst case: O(n) for skewed tree.
Balanced tree: O(log n).
