
def greedy_change(amount, coins):
    coins = sorted(coins, reverse=True)

    result = []

    for coin in coins:
        count = amount // coin

        result.extend([coin] * count)

        amount = amount % coin

    if amount != 0:
        return None

    return result

