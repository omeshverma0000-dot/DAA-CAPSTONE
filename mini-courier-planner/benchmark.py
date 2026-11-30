import random
import time
import matplotlib.pyplot as plt

def bubble_sort(values):
    a = values[:]
    for i in range(len(a)):
        swapped = False
        for j in range(0, len(a) - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a

def insertion_sort(values):
    a = values[:]
    for i in range(1, len(a)):
        key, j = a[i], i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

def run_benchmarks():
    sizes = [100, 250, 500, 750]
    rows = []
    sort_times, dp_times = [], []
    for n in sizes:
        values = [random.randint(1, 10000) for _ in range(n)]
        start = time.perf_counter()
        insertion_sort(values)
        sorting_ms = (time.perf_counter() - start) * 1000

        weights = [random.randint(1, 10) for _ in range(min(n, 100))]
        profits = [random.randint(1, 100) for _ in weights]
        capacity = 100
        start = time.perf_counter()
        dp = [0] * (capacity + 1)
        for weight, profit in zip(weights, profits):
            for w in range(capacity, weight - 1, -1):
                dp[w] = max(dp[w], profit + dp[w - weight])
        knapsack_ms = (time.perf_counter() - start) * 1000
        rows.append({"n": n, "sorting_ms": sorting_ms, "knapsack_ms": knapsack_ms})
        sort_times.append(sorting_ms)
        dp_times.append(knapsack_ms)

    plt.figure()
    plt.plot(sizes, sort_times, marker="o", label="Insertion sort")
    plt.plot(sizes, dp_times, marker="s", label="Knapsack DP (up to 100 items)")
    plt.xlabel("Input size (n)")
    plt.ylabel("Runtime (milliseconds)")
    plt.title("Mini-Courier Planner: Runtime Comparison")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("docs/runtime_chart.png", dpi=150)
    plt.close()
    return rows
