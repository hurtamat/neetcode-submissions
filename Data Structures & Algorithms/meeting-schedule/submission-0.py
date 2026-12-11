"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda i: i.start)
        if not intervals:
            return True
        
        start = intervals[0].start - 1

        for inter in intervals:
            if start > inter.start:
                return False
            else:
                start = inter.end

        return True
