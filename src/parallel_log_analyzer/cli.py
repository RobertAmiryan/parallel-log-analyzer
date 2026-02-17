import argparse
import os
import time


def main():
    parser = argparse.ArgumentParser(
        description="Parallel Log Analyzer - GIL vs GIL-Free Benchmark Tool"
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # Generate command
    gen_parser = subparsers.add_parser("generate", help="Generate synthetic log file")
    gen_parser.add_argument("--lines", type=int, default=1000000)
    gen_parser.add_argument("--output", type=str, default="logs.txt")

    # Analyze command
    analyze_parser = subparsers.add_parser("analyze", help="Analyze log file")
    analyze_parser.add_argument("--input", type=str, default="logs.txt")
    analyze_parser.add_argument("--threads", type=int, default=os.cpu_count())

    args = parser.parse_args()

    if args.command == "generate":
        generate_logs(args.lines, args.output)

    elif args.command == "analyze":
        analyze_logs(args.input, args.threads)


def generate_logs(lines, output):
    print(f"Generating {lines} log lines...")
    with open(output, "w") as f:
        for i in range(lines):
            f.write(f"{i} INFO user{i%100} Request processed in {i%500}ms\n")
    print("Done.")


def analyze_logs(filepath, threads):
    print(f"Analyzing {filepath} using {threads} threads")
    start = time.time()

    count = 0
    with open(filepath) as f:
        for line in f:
            if "INFO" in line:
                count += 1

    print("INFO lines:", count)
    print("Time:", time.time() - start)