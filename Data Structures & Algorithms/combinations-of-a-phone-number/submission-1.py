class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        result = []
        digitMap = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "qprs",
            "8": "tuv",
            "9": "wxyz",
        }

        digits
        def backtrack(i, curr):
            if len(curr)==len(digits):
                result.append(curr)
                return
            for option in digitMap[digits[i]]:
                backtrack(i+1, curr+option)

        if digits:
            backtrack(0,"")
            
        return result