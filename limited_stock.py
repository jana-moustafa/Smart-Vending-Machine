INF = float('inf')


def dp_change_limited(amount, coins, stock):
    """
    Minimum number of coins to make `amount` when the machine holds
    only a limited number of each coin.

    coins : list of denominations, e.g. [25, 50, 100]
    stock : dict {coin: how many of this coin the machine has}

    dp[j][v] = minimum coins needed to make value v using only the
               first j coin types (each type used at most stock[coin] times)

    Returns the list of coins, or None if exact change is not possible.
    Time: O(A * n * S)  where S = max stock of a coin   Space: O(A * n)
    """
    n = len(coins)

    dp = [[INF] * (amount + 1) for _ in range(n + 1)]
    choice = [[0] * (amount + 1) for _ in range(n + 1)]  # how many coins of type j

    dp[0][0] = 0

    for j in range(1, n + 1):
        coin = coins[j - 1]
        limit = stock.get(coin, 0)

        for v in range(amount + 1):
            best = INF
            best_k = 0

            # use k coins of this type, never more than the stock allows
            for k in range(0, min(limit, v // coin) + 1):
                candidate = dp[j - 1][v - k * coin] + k

                if candidate < best:
                    best = candidate
                    best_k = k

            dp[j][v] = best
            choice[j][v] = best_k

    if dp[n][amount] == INF:
        return None

    # Reconstruct the solution
    result = []
    v = amount

    for j in range(n, 0, -1):
        k = choice[j][v]
        result.extend([coins[j - 1]] * k)
        v -= k * coins[j - 1]

    return sorted(result, reverse=True)


# ---------------------------------------------------------------
# Visualization of the DP table (step by step)
# ---------------------------------------------------------------

def _fmt(value):
    return "INF" if value == INF else str(value)


def _print_table(coins, stock, dp, filled_rows, current=None):
    """
    Print the DP table.
    Cells that are not computed yet are shown as '?'.
    The cell being computed now is shown inside [ ].
    """
    amount = len(dp[0]) - 1

    print("\n" + " " * 16 + "".join(f"{v:^6}" for v in range(amount + 1)))
    print(" " * 16 + "-" * (6 * (amount + 1)))

    for j in range(len(coins) + 1):

        if j == 0:
            label = "no coins"
        else:
            label = f"coin {coins[j - 1]} (x{stock.get(coins[j - 1], 0)})"

        cells = ""

        for v in range(amount + 1):

            if j < filled_rows or j == 0:
                text = _fmt(dp[j][v])
            elif j == filled_rows and (current is not None and v <= current[1]):
                text = _fmt(dp[j][v])
            else:
                text = "?"

            if current is not None and current == (j, v):
                text = "[" + text + "]"

            cells += f"{text:^6}"

        print(f"{label:<15}|" + cells)


def visualize_dp(amount, coins, stock, step_by_step=True):
    """
    Fill the limited-stock DP table and show every step.
    Row j = "we may use the first j coin types", column v = amount.
    """
    n = len(coins)

    dp = [[INF] * (amount + 1) for _ in range(n + 1)]
    choice = [[0] * (amount + 1) for _ in range(n + 1)]
    dp[0][0] = 0

    mode = "step" if step_by_step else "all"

    print("\n===== DP TABLE VISUALIZATION =====")
    print("Coins :", coins)
    print("Stock :", {c: stock.get(c, 0) for c in coins})
    print("Amount:", amount)
    print("\nRow 0 = no coins at all: only amount 0 is possible (0 coins).")

    _print_table(coins, stock, dp, filled_rows=1)

    step = 0

    for j in range(1, n + 1):
        coin = coins[j - 1]
        limit = stock.get(coin, 0)

        print(f"\n--- Row {j}: adding coin {coin} (stock = {limit}) ---")

        for v in range(amount + 1):
            step += 1
            max_k = min(limit, v // coin)

            if mode == "step":
                print(f"\nStep {step}: coin = {coin}, amount = {v}, "
                      f"max coins we can use = min(stock {limit}, {v}//{coin}) = {max_k}")

            best = INF
            best_k = 0

            for k in range(0, max_k + 1):
                prev = dp[j - 1][v - k * coin]
                candidate = prev + k

                if mode == "step":
                    print(f"   use {k} x {coin}: row above at {v - k * coin} "
                          f"= {_fmt(prev)}  -> total = {_fmt(candidate)}")

                if candidate < best:
                    best = candidate
                    best_k = k

            dp[j][v] = best
            choice[j][v] = best_k

            if mode == "step":
                print(f"   => dp[{j}][{v}] = {_fmt(best)}"
                      + (f"  (use {best_k} x {coin})" if best != INF else "  (impossible)"))

                _print_table(coins, stock, dp, filled_rows=j, current=(j, v))

                mode = _ask_next(mode)

        if mode == "row":
            mode = "step"

        if mode != "step":
            print(f"\nRow {j} finished:")
            _print_table(coins, stock, dp, filled_rows=j + 1)

    print("\n===== FINAL TABLE =====")
    _print_table(coins, stock, dp, filled_rows=n + 1)

    # Reconstruction
    print("\nAnswer for amount", amount, ":", end=" ")

    if dp[n][amount] == INF:
        print("exact change only (cannot give change with the current stock)")
        return None

    print(dp[n][amount], "coins")

    result = []
    v = amount

    print("Backtracking:")

    for j in range(n, 0, -1):
        k = choice[j][v]

        if k > 0:
            print(f"   row {j}: use {k} x {coins[j - 1]}  (remaining {v} -> {v - k * coins[j - 1]})")

        result.extend([coins[j - 1]] * k)
        v -= k * coins[j - 1]

    result.sort(reverse=True)
    print("Coins:", result)

    return result


def _ask_next(mode):
    answer = input("\n[Enter] next step | r = finish this row | a = run all: ").strip().lower()

    if answer == "a":
        return "all"

    if answer == "r":
        return "row"

    return "step"
