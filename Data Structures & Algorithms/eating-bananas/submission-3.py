class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
    
        def calculate_hours(rate): # goal of this is to take the eating rate and simulate a runthrough
                                   # returns the number of hours it took
            pileno = 0
            hours = 0

            for bananas in piles:
                hours += (bananas + rate - 1) // rate

            return hours

        left, right = 1, max(piles) # these are the rates of sped
        
        while left < right:
            mid = (left + right) // 2
            hours = calculate_hours(mid)

            if hours > h: # means we are too slow
                left = mid + 1
            else: # valid speed, but try to go slower
                right = mid
            
        return left


