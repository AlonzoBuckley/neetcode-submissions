# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        #base case empty tree
        if root:
            #swap
            left = root.left
            right = root.right
            root.left = right
            self.invertTree(root.left) #traverse children 
            
            root.right = left
            self.invertTree(root.right)
        return root
        

        