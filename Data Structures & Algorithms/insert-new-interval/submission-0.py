class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        rlist = []
        i = 0
        sn, en = newInterval

        while i < len(intervals) and intervals[i][1] < sn:
            rlist.append(intervals[i])
            i+=1

        while i < len(intervals) and intervals[i][0]<= en:
            sn, en = min(intervals[i][0],sn), max(intervals[i][1], en)
            i+=1
        rlist.append([sn,en])


        while i < len(intervals) and intervals[i][0]>en:
            rlist.append(intervals[i])
            i+=1

        return rlist                
        