# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        ret = 0
        
        def dfs(node: TreeNode, highest):
            nonlocal ret
            if not node:
                return

            if node.val >= highest:
                
                ret += 1

            dfs(node.left, max(highest, node.val))
            dfs(node.right, max(highest, node.val))

        if not root:
            return 0
        dfs(root, -101)

        return ret

        