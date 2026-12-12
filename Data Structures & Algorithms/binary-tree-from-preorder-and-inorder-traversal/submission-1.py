# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        positions = {value: i for i, value in enumerate(inorder)}
        pre_index = 0

        def dfs(left: int, right: int) -> TreeNode | None:
            nonlocal pre_index

            if left >= right:
                return None

            value = preorder[pre_index]
            pre_index += 1

            node = TreeNode(value)
            mid = positions[value]

            node.left = dfs(left, mid)
            node.right = dfs(mid + 1, right)
            return node

        return dfs(0, len(inorder))