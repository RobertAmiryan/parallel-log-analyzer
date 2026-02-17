import time
import math
import os
import matplotlib.pyplot as plt
from threading import Thread


# -------------------------
# CPU Heavy Workload
# -------------------------

def cpu_workload():
    total = 0
    for i in range(1_500_000):
        total += math.sin(i) * math.cos(i)
    return total


def worker():
    cpu_workload()


# -------------------------
# Benchmark Runner
# -------------------------

def run_benchmark(thread_count):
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

    print("Running comparison benchmark...")

    # Results containers
    gil_results = []
    nogil_results = []

    # IMPORTANT:
    # Run using:
    # python3 → GIL Python
    # python → GIL-free Python (your build)

    print("\nRunning GIL Python benchmark...")
    for threads in thread_counts:
        print(f"Threads: {threads}")
        gil_results.append(run_benchmark(threads))

    print("\nRunning GIL-Free Python benchmark...")
    for threads in thread_counts:
        print(f"Threads: {threads}")
        nogil_results.append(run_benchmark(threads))

    # -------------------------
    # Plot Graph
    # -------------------------

    plt.figure(figsize=(12, 7))

    plt.plot(thread_counts, gil_results, marker="o", label="Python 3.10 GIL")
    plt.plot(thread_counts, nogil_results, marker="o", label="Python 3.13 No-GIL")

    plt.xlabel("Threads")
    plt.ylabel("Execution Time (seconds)")
    plt.title("GIL vs GIL-Free Python Performance Comparison")

    plt.legend()
    plt.grid(True)

    output_file = "benchmarks/gil_comparison_graph.png"
    plt.savefig(output_file)

    print(f"\nGraph saved to {output_file}")


if __name__ == "__main__":
    main()