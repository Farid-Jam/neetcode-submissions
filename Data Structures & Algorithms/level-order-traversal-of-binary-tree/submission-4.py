# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        res = []
        queue = deque()
        queue.append((0, root))
        level = []

        while queue:
            depth, node = queue.popleft()

            if depth > len(res):
                res.append(level)
                level = []

            level.append(node.val)
            
            if node.left:
                queue.append((depth + 1, node.left)) 
                
            if node.right:
                queue.append((depth + 1, node.right))
        
        res.append(level)

        return res