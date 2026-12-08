
def dp_change(amount, coins):

    # DP table
    dp = [float('inf')] * (amount + 1)

    # Store the last coin used
    parent = [0] * (amount + 1)

    dp[0] = 0

    # Calculate minimum number of coins
    for value in range(1, amount + 1):

        for coin in coins:

            if coin <= value:

                if dp[value - coin] + 1 < dp[value]:

                    dp[value] = dp[value - coin] + 1

                    parent[value] = coin

    # Check if exact change is possible
    if dp[amount] == float('inf'):
        return None

    # Reconstruct the optimal solution
    result = []

    current = amount

    while current > 0:

        coin = parent[current]

        result.append(coin)

        current -= coin

    return result

