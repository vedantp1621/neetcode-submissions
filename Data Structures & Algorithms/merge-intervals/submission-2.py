  
        # we're given an array of intervals and need to merge the overlapping ones. 
        # the return is an array of the non overlapping merged intervals

        # how do we detect an overap: if the right of int 1 is beyond the left of int two
        # in that case, we take the smallest left and largest right and build the new int

        # if the input is not sorted, we have to sort by the start index

        # major part of this is understanding that we are using the res list to 
        # track the current merger that we are on
    
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0]) # this is the trickiest part to understand
        res = [intervals[0]]

        for interval in intervals:
            if res[-1][1] >= interval[0]: # we have to merge into the last merger
                res[-1][1] = max(res[-1][1], interval[1]) # update the right 
                continue

            res.append(interval)
    
        return res











        