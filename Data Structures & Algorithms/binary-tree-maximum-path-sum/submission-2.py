# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        max_sum = float('-inf')
        def PathDFS(node):
            nonlocal max_sum

            if node is None:
                return 0
            
            leftMax = max(0 , PathDFS(node.left))
            rightMax = max(0 , PathDFS(node.right))

            included_path_sum = node.val + rightMax + leftMax
            max_sum = max(max_sum , included_path_sum)

            return node.val + max(0, rightMax, leftMax)  
        #Take current node + either left max or right max or neither

        PathDFS(root)
        return max_sum 
            

        