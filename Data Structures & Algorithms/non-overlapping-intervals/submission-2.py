class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        
        intervals.sort(key= lambda x: x[1])

        result = []

        for interval in intervals:
            
            if not result or result[-1][1] <= interval[0]:
                result.append(interval)

        return len(intervals) - len(result)