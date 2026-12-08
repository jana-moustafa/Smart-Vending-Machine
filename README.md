
# Smart Vending Machine

## Project Description

A Smart Vending Machine that calculates the minimum
number of coins needed to return change.

This project compares two algorithms:

- Greedy Algorithm
- Dynamic Programming

## Coin System

The default coin denominations are:

[25, 50, 100, 500, 1000, 2000]

All amounts are represented in piasters.

## Features

1. Calculate change using Greedy.
2. Calculate optimal change using Dynamic Programming.
3. Reconstruct the optimal coin solution.
4. Demonstrate a Greedy counterexample.
5. Compare experimental running times.
6. Visualize performance using a graph.

## Counterexample

Coins: [1, 3, 4]

Amount: 6

Greedy Solution: [4, 1, 1]

Dynamic Programming Solution: [3, 3]

Greedy uses 3 coins, while DP uses only 2.

## Time Complexity

Greedy: O(n + k) when returning a list of coins.

Dynamic Programming: O(A * n)

Where:

- A = Change amount
- n = Number of coin denominations
- k = Number of returned coins

## Space Complexity

Greedy: O(k) for the returned list.

Dynamic Programming: O(A)

## Installation

Install the required library:

pip install -r requirements.txt

## Run

python main.py
