# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot: #empty subroot tree
            return True
        if not root: #empty root tree
            return False
        if self.isSameTree(root, subRoot): #check if same tree
            return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot) #recurisve call till subroot and root tree are equal at the each trees root
        
    
    
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q: #both are empty 
            return True
        if not p or not q or p.val != q.val: #missing child or values are not equal
            return False
        return self.isSameTree(p.left,q.left) and self.isSameTree(p.right,q.right)