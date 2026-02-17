import time
import os
import math
import matplotlib.pyplot as plt
from threading import Thread


# CPU intensive workload
def cpu_workload():
    total = 0
    for i in range(2_000_000):
        total += math.sin(i) * math.cos(i)
    return total


def worker():
    cpu_workload()


def run_test(thread_count):
    threads = []

    start = time.time()

    for _ in range(thread_count):
        t = Thread(target=worker)
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    return time.time() - start


def main():
    cpu_cores = os.cpu_count()

    thread_counts = list(range(1, cpu_cores * 2 + 1))
    results = []

    print("Running scaling benchmark...")

    for threads in thread_counts:
        print(f"Testing {threads} threads")
        t = run_test(threads)
        results.append(t)

    # Plot graph
    plt.figure(figsize=(10, 6))
    plt.plot(thread_counts, results, marker="o")

    plt.xlabel("Number of Threads")
    plt.ylabel("Execution Time (seconds)")
    plt.title("Parallel Scaling Performance")

    plt.grid(True)

    output_file = "benchmarks/scaling_graph.png"
    plt.savefig(output_file)

    print(f"\nGraph saved to {output_file}")


if __name__ == "__main__":
    main()