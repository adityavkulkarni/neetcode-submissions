class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: (x[0], x[1]))
        res = [intervals[0]]
        cnt = 0
        for i in range(1, len(intervals)):
            if intervals[i][0] < res[-1][1]:
                if intervals[i][1] < res[-1][1]:
                    res[-1] = intervals[i]
                cnt += 1
            else:
                res.append(intervals[i])
        # print(res)
        return cnt