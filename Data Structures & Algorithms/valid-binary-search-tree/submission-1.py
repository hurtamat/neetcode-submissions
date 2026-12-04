# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
    
        def dfs( root: Optional[TreeNode], mi: int, ma: int) -> bool:
            if not root:
                return True

            if not (root.val > mi and root.val < ma):
                return False 

            l = dfs(root.left, mi, min(ma, root.val))
            r = dfs(root.right, max(mi, root.val), ma)

            if root.left:
                if not root.val > root.left.val:
                    return False
         
            if root.right:
                if not root.val < root.right.val:
                    return False

            return r and l

        return dfs(root,float('-inf'), float('inf'))


        
        