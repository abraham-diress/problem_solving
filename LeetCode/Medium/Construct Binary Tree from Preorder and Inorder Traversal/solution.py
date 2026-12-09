class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        idx = {v: i for i, v in enumerate(inorder)}
        self.p = 0
        def build(lo, hi):
            if lo > hi:
                return None
            val = preorder[self.p]
            self.p += 1
            node = TreeNode(val)
            mid = idx[val]
            node.left = build(lo, mid - 1)
            node.right = build(mid + 1, hi)
            return node
        return build(0, len(inorder) - 1)
