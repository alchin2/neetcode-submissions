class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        
        def to_dec(num: str) -> int:
            res = 0
            for i in range(len(num)):
                digit = ord(num[i]) - ord('0')
                res = res * 10 + digit

            return res

        return str(to_dec(num1)*to_dec(num2))
