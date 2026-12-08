# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = 0
        answer = root.val

        def dfs(node):
            nonlocal count, answer

            if node is None:
                return

            dfs(node.left)

            count += 1
            if count == k:
                answer = node.val

            dfs(node.right)

        dfs(root)
        return answer