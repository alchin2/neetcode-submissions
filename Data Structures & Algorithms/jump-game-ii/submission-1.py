class Solution:
    def jump(self, nums: List[int]) -> int:
        # dynamic programming 
        # dp[i] = minimum jumps to get to index i
        n = len(nums)
        dp = [math.inf] * n
        dp[0] = 0
        
        next_idx = 1
        
        for i in range(n):
            # take max jump (greedy)
            max_reach = min(n - 1, i + nums[i])
            
            # fill in empty slots not changed alr
            while next_idx <= max_reach:
                dp[next_idx] = dp[i] + 1
                next_idx += 1
                
        return dp[-1]
