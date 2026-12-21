class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        n = len(nums)
        seen = [0] * n

        for num in nums:
            adj = num-1
            if seen[adj] != 0:
                return num 
            seen[adj] = 1

        return -1