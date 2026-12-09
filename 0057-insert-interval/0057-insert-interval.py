class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        i = 0

        while i < len(intervals):
            curr = intervals[i]

            # Current interval is completely before newInterval
            if curr[1] < newInterval[0]:
                i += 1

            # Current interval is completely after newInterval
            elif curr[0] > newInterval[1]:
                intervals.insert(i, newInterval)
                return intervals

            # Overlapping intervals
            else:
                newInterval[0] = min(newInterval[0], curr[0])
                newInterval[1] = max(newInterval[1], curr[1])
                intervals.pop(i)

        intervals.append(newInterval)
        return intervals