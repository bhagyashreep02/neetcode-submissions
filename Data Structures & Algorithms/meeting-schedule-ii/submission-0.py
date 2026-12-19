"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start=sorted([i.start for i in intervals])
        end=sorted([i.end for i in intervals])

        left=0
        right=0
        res=0
        room=0

        while left<len(intervals):
            if start[left]<end[right]:
                room+=1
                left+=1
            else:
                room-=1
                right+=1

            res=max(res, room)
        return res


