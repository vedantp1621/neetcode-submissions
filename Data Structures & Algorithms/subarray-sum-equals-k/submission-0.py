class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # tricky one - key insight is that if the prefixsum of j - prefixsum of i = k
        # then the subarray from i to j has sum k (we know that the window between inc
        # the sum by k)

        current_sum = 0
        count = 0
        prefix_counts = {0: 1} # purely to count the number of counts for each prefix

        for num in nums:
            current_sum += num # add this number to the running sum
            count += prefix_counts.get(current_sum - k, 0) # we're checking if there is a prefix that
                                                           # if added to this sum, would equal k (since pre
                                                           # fix is before)

            # update the running prefixes
            prefix_counts[current_sum] = prefix_counts.get(current_sum, 0) + 1

        return count