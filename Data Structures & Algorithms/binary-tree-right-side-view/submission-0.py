# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        def traverse_dfs(node, level):
            if not node:   #Also solvable in BFS 
                return
            
            if level == len(path):#First time seen on current level on right side
                path.append(node.val)
            
            traverse_dfs(node.right, level+1)
            traverse_dfs(node.left, level+1)
        
        path = []
        traverse_dfs(root, 0)

        return path

        


            
        