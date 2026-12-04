class Solution:
    def longestPalindrome(self, s: str) -> str:
        '''
        key insight for this problem is that we have to start at the center and expand outward
        to process each possible one, we have an outer loop that calls the expand process on each
        element in the string. we have to account for even and odd sized palindromes as well
        '''
        maxlen = 0
        maxstart = 0

        def expand(left, right): # function goal is to move ptrs outwards until palindrome is invalid
            nonlocal maxlen, maxstart
            
            while left >= 0 and right < len(s) and s[left] == s[right]:

                if right-left + 1 > maxlen:
                    maxlen = right-left+1
                    maxstart = left
                 
                left -= 1
                right += 1
                
        for i in range(len(s)):
            expand(i, i+1) # even palindrome (no unique center)
            expand(i, i)# odd palindrome


        return s[maxstart:maxstart+maxlen]
            