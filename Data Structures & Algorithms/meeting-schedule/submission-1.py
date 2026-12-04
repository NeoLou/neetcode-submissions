"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # duplicate start time = fail
        # sort intervals by start time, then check for end_time_1 < start_time 2
        if not intervals:
            return True
        sorted_intervals = sorted(intervals, key=lambda x: x.start)
        prev_interval = sorted_intervals[0]
        for interval in sorted_intervals[1:]:
            if interval.start < prev_interval.end:
                return False
            prev_interval = interval
        return True
