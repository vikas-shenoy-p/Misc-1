class Solution:
    def distributeCoins(self, root: Optional[TreeNode]) -> int:
        #KEY: look at each EDGE. A subtree with more coins than nodes MUST send the extra up through the edge to its
        #parent; with fewer, the missing coins MUST come down through it. 
        #Either way |coins - nodes| coins cross that edge = |coins - nodes| moves. Answer = sum over every edge
        #excess(node) = node.val - 1 + excess(left) + excess(right)  (keep 1 coin, pass the rest up; negative = needs coins)
        #needs the children's excess first -> POSTORDER
        #TC O(n), SC O(h) recursion
        moves=0

        def dfs(node): #returns excess of this subtree = coins - nodes
            nonlocal moves #reassigned
            #base
            if not node: return 0 #empty subtree: 0 coins, 0 nodes
            #logic
            left=dfs(node.left) #extra (+) or missing (-) coins in the left subtree
            right=dfs(node.right)
            moves+=abs(left)+abs(right) #coins that must cross the edges to the left and right child
            return node.val-1+left+right #this subtree's excess, passed up to the parent
        dfs(root)
        return moves
