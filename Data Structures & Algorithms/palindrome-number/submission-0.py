class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0 or (x%10 == 0 and x != 0):
            return False

        # run this loop until the number we are building up is larger than the input
        # input shrinks at a factor of 10 and reverse grows at a factor of 10
        reverseno = 0
        while reverseno < x: 
            lastdig = x%10 # gives us the very last digit of the number (the remainder)

            reverseno = reverseno * 10 + lastdig
            x = x // 10 # shrink by 10

        # stop when reverseno is at least bigger than x

        return reverseno == x or reverseno//10 == x