class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # First pass: precompute prefix sums
        prefix = [0]

        for num in nums:
            prefix.append(prefix[-1] + num) # 

        # Second pass: count subarrays summing to k
        prefix_counts = {0: 1}
        count = 0

        for i in range(1, len(prefix)):
            needed = prefix[i] - k
            count += prefix_counts.get(needed, 0)

            prefix_counts[prefix[i]] = (
                prefix_counts.get(prefix[i], 0) + 1
            )
        return count