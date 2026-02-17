import time
import os
from threading import Thread
import math


# CPU heavy workload (good for GIL testing)
def cpu_workload(iterations: int):
    total = 0
    for i in range(iterations):
        total += math.sin(i) * math.cos(i)
    return total


def worker():
    cpu_workload(2_000_000)


def run_benchmark(thread_count: int):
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
    cpu_count = os.cpu_count()

    print(f"CPU Logical Cores Detected: {cpu_count}")
    print("\nThread Scaling Benchmark\n")

    results = []

    # Test scaling from 1 → CPU cores × 2
    for threads in range(1, cpu_count * 2 + 1):
        print(f"Running with {threads} threads...")
        t = run_benchmark(threads)
        results.append((threads, t))

    print("\nResults:")
    print("Threads | Time (seconds)")
    print("-" * 30)

    for threads, t in results:
        print(f"{threads:7d} | {t:.2f}")


if __name__ == "__main__":
    main()