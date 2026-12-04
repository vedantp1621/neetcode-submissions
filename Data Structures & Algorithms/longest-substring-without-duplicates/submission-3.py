class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        '''
        two pointer sliding window approach where we keep a set to track that
        the window size is equivalent to the set size. that tells us that 
        there are no duplicates. when the set size exceeds, shave the left side until it doesnt exceed
        '''

        left = 0
        seen = set()
        maxLength = 0 # tracker 

        for right in range(len(s)): # explore the right pointer forward

            while s[right] in seen: # the new visited element will break the rule, so we shave the left
                seen.remove(s[left])
                left += 1

            seen.add(s[right]) # otherwise, we can add this to the window and move on
            maxLength = max(maxLength, right-left + 1) # update the maxwindow

        return maxLength
