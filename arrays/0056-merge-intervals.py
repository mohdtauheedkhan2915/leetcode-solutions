class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()  # sort by start time
        result = [intervals[0]]

        for start, end in intervals[1:]:
            prev = result[-1]
            if start <= prev[1]:       # overlaps → extend
                prev[1] = max(prev[1], end)
            else:                        # gap → new interval
                result.append([start, end])

        return result
