class Solution:
    def majorityElement(self, nums):
        res = count = 0

        # statistically, if we increment when we see a candidate's counterpart, and decremenet if not, the majority oen shoudl survive

        [4,2,1,4,3,4,4]

        for num in nums:
            if count == 0:
                res = num
            count += (1 if num == res else -1)
        return res