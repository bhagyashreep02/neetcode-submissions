class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[0])

        count = 0
        i = 1

        while i < len(intervals):
            if intervals[i-1][1] > intervals[i][0]:
                count += 1

                if intervals[i-1][1] > intervals[i][1]:
                    intervals.pop(i-1)
                else:
                    intervals.pop(i)
            else:
                i += 1

        return count