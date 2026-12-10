class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:


        dp = [amount + 1] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount + 1):

            for coin in coins:
                if i - coin >= 0: 
                    dp[i] = min(dp[i], 1 + dp[i - coin])

        return dp[amount] if dp[amount] != amount + 1 else -1

        """ 
            i, 
            6, 
                6 - 1 = 5
                6 - 5 = 1
            coins = [1,5,10], amount = 12
            12
                2
                    -10 = -8 invalid
                    -5 = -3, invalid
                    - 1 = 1
                            - 1 = 0 - total = 3 coins
                7
                    2
                        1
                            0 - total 4 coins
                    6

                11
                    1
                        0 - total 3
                    6
                    10

                min = 3

            12
                = 1 + min(dp[2],dp[7],dp[11]) = 3
                dp[2]
                    = 1 + min(dp[1]) = 2

            dp[0] = 0
            dp[1] = 1 + dp[0]
            dp[2] = 1 + min()

            coins = [3,5,10], amount = 7
            7
                2
                4
                    1
            not possible, return -1
        """