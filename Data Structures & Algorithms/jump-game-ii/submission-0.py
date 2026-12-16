class Solution:
    def jump(self, nums: List[int]) -> int:
        # dynamic programming 
        # dp[i] = minimum jumps to get to index i
        dp = [math.inf] * len(nums)
        dp[0] = 0

        for i in range(len(nums)):
            for jump in range(1, nums[i] + 1):
                if i + jump < len(nums):
                    dp[i + jump] = min(dp[i + jump], dp[i] + 1)

        return dp[-1]
