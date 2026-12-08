
import time
import matplotlib.pyplot as plt

from greedy import greedy_change
from dynamic_programming import dp_change

COINS = [25, 50, 100, 500, 1000, 2000]


def performance_analysis():

    amounts = [1000, 5000, 10000, 20000, 40000]

    greedy_times = []
    dp_times = []

    print("\n===== PERFORMANCE ANALYSIS =====")

    for amount in amounts:

        # Measure Greedy time
        start = time.perf_counter()

        greedy_change(amount, COINS)

        greedy_time = time.perf_counter() - start

        # Measure DP time
        start = time.perf_counter()

        dp_change(amount, COINS)

        dp_time = time.perf_counter() - start

        greedy_times.append(greedy_time)
        dp_times.append(dp_time)

        print("\nAmount:", amount)
        print("Greedy Time:", greedy_time)
        print("DP Time:", dp_time)

    # Draw comparison graph
    plt.plot(amounts, greedy_times, marker='o',
             label='Greedy')

    plt.plot(amounts, dp_times, marker='o',
             label='Dynamic Programming')

    plt.xlabel("Change Amount (Piasters)")
    plt.ylabel("Running Time (Seconds)")

    plt.title("Greedy vs Dynamic Programming")

    plt.legend()
    plt.grid()

    plt.savefig("performance_graph.png")

    plt.show()


if __name__ == "__main__":
    performance_analysis()

