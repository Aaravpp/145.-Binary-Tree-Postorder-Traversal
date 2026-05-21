class Solution(object):
    def postorderTraversal(self, root):
        ans = []

        def traversal(curr):
            if not curr:
                return
            traversal(curr.left)
            traversal(curr.right)
            ans.append(curr.val)
        
        traversal(root)
        return ans