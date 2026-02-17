import sys
import time
from collections import Counter


def analyze(file_path):
    start = time.time()

    errors = Counter()

    with open(file_path) as f:
        for line in f:
            if "ERROR" in line:
                parts = line.split()
                if len(parts) > 2:
                    errors[parts[2]] += 1

    print("Top error users:")
    for user, count in errors.most_common(10):
        print(user, count)

    print("Time:", time.time() - start)


def main():
    if len(sys.argv) < 2:
        print("Usage: python analyze_logs.py <file>")
        return

    analyze(sys.argv[1])


if __name__ == "__main__":
    main()