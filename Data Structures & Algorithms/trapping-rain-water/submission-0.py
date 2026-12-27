class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        if n == 0: 
            return 0
        water = 0

        prefix_max_height = [0] * n
        prefix_max_height[0] = height[0]
        # prefix max height
        for i in range(1,n):
            prefix_max_height[i] = max(prefix_max_height[i-1], height[i])
        
        # suffix max height
        suffix_max_height = [0] * n
        suffix_max_height[n-1] = height[n-1]
        for i in range(n-2, -1, -1):
            suffix_max_height[i] = max(suffix_max_height[i+1], height[i])

        for i in range(n):
            water += min(prefix_max_height[i], suffix_max_height[i]) - height[i]

        return water
