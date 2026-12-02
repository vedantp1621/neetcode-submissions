class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:

        # given arr cost where each ind is the cost of that step 
        # this is a dynamic programming question, where twe explore the jump 2 steps approach and the jump 1 step approach and then store them
        # once we store them, we return the last elem in the array


        n = len(cost)

        dp = [0] * (n + 1)

        dp[0] = 0
        dp[1] = 0

        for i in range(2, n + 1):
            dp[i] = min(dp[i-2] + cost[i-2], dp[i-1] + cost[i-1])

        return dp[n]


        