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

        for right in range(len(s)):

            while s[right] in seen: # the new visited element broke the rule, so we shave the left
                seen.remove(s[left])
                left += 1

            seen.add(s[right])
            maxLength = max(maxLength, right-left + 1)

        return maxLength
