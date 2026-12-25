# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot: #empty subroot can always be a subtree for root
            return True
        if not root: #subroot cannot be possible if root is empty
            return False
        if self.isSameTree(root, subRoot): #call isSameTree function, if true then subtree exist
            return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot) #have not found a matching node yet

    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q: #both are empty 
            return True
        if not p or not q or p.val != q.val: #missing child or values are not equal
            return False
        return self.isSameTree(p.left,q.left) and self.isSameTree(p.right,q.right)
        


        