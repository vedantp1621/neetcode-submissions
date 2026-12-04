class Solution:
    def longestPalindrome(self, s: str) -> str:
        '''
        we have to find the center and expand around. if the two char equal, we expand both
        if they're not equal, we recurse two branches where one expands the left ptr and one where one which expands the right pointer. t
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
            