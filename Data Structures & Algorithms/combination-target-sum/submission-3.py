class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        sequences = []
        run = []

        def branch(start, remaining): # start is the index from which we can look forward, remaining is the value that we have to fill
            if remaining == 0: # none left
                sequences.append(run.copy())
                return
            if remaining < 0: # we went over
                return

            for i in range(start, len(nums)):
                run.append(nums[i])
                branch(i, remaining-nums[i])
                run.pop() # we dont ahve to call again because the loop moving on simulates us skipping that element

        branch(0, target)
        return sequences
