class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        res = [intervals[0]]

        for interval in intervals[1:]:
            if interval[0] <= res[-1][1]:
                x, y = res.pop()
                newInterval = [min(interval[0], x), max(interval[1], y)]
                res.append(newInterval)
            else:
                res.append(interval)
        
        return res