import random
import sys

LOG_LEVELS = ["INFO", "WARNING", "ERROR", "DEBUG"]
USERS = [f"user{i}" for i in range(100)]


def generate_logs(lines: int, output_file: str):
    with open(output_file, "w") as f:
        for i in range(lines):
            level = random.choice(LOG_LEVELS)
            user = random.choice(USERS)
            latency = random.randint(1, 500)

            f.write(f"{i} {level} {user} Request {latency}ms\n")


def main():
    if len(sys.argv) < 3:
        print("Usage: python generate_logs.py <lines> <output_file>")
        return

    lines = int(sys.argv[1])
    output = sys.argv[2]

    print(f"Generating {lines} log lines → {output}")
    generate_logs(lines, output)
    print("Done.")


if __name__ == "__main__":
    main()