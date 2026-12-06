class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # we have a target ammount of money, and an assortment of coins in a list
        # goal is to returnt he fewest # of coins that are needed to make the exact
        # amount

        # we can use the // operator to decide how much of a given coin we need 
        # track the remaining value as we process, that will guide our next step
        # at each step: we consider the remaining value (greedy approach)

        # at each step, we choose the highest possible coin option. we subtract that from 
        # remaining and add it as a coin to our res list
        # target = 6 coins = 1, 3, 4. greedy is not optimal here
        # we use dynamic programming approach where dp[i] is the fewest coins needed to make that value

        dp = [float("inf")] * (amount + 1) # dp[value] = lowest # coins needed to make value
        dp[0] = 0

        for value in range(1, amount + 1): # iterate through each possible amount (goal is to 
                                      # get the best possible # coins for that value)

            for coin in coins: # go through each coin and consider only the eligible ones
                if coin <= value: 
                    dp[value] = min(dp[value], dp[value-coin] + 1)

        if dp[amount] == float("inf"):
            return -1
        return dp[amount]

            
