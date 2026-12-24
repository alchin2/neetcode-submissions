class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        s = sorted(intervals, key=lambda x: x[0])
        rlist = []
        i = 0

        while i < len(s):
            ns1, ns2 = s[i][0], s[i][1]

            while i + 1 < len(s) and s[i + 1][0] <= ns2:
                ns2 = max(ns2, s[i + 1][1])
                i += 1

            rlist.append([ns1, ns2])
            i += 1

        return rlist
        