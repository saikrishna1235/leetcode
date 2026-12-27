class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        output = []
        idx, total = 0, len(intervals)
        while idx < total and intervals[idx][1] < newInterval[0]:
            output.append(intervals[idx]); idx += 1
        while idx < total and intervals[idx][0] <= newInterval[1]:
            newInterval = [min(newInterval[0], intervals[idx][0]), max(newInterval[1], intervals[idx][1])]; idx += 1
        return output + [newInterval] + intervals[idx:]