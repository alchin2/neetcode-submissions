class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0

        def countPalindromes(l: int, r: int) -> int:
            count = 0
            while l >= 0 and r < len(s):
                if s[l] != s[r]:
                    break
                count += 1
                l -= 1
                r += 1
            return count

        for i in range(len(s)):
            res += countPalindromes(i, i)
            res += countPalindromes(i, i + 1)

        return res
