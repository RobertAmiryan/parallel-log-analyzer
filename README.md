# Parallel Log Analyzer

A Python tool demonstrating GIL (Global Interpreter Lock) vs GIL-free Python performance scaling when analyzing large log files.

## Features

- Generate synthetic log files for testing
- Analyze logs with configurable thread counts
- Benchmark performance differences between GIL-locked and GIL-free implementations
- Compare scaling behavior across different numbers of threads

## Requirements

- Python 3.10+
- Linux/Unix environment for optimal benchmarking

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/parallel-log-analyzer.git
cd parallel-log-analyzer

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -e .
```

### Development

For development and testing, install with dev dependencies:

```bash
pip install -e ".[dev]"
```

## Usage

### Generate Log File

Generate a synthetic log file with the specified number of lines:

```bash
parallel-log-analyzer generate --lines 1000000 --output logs.txt
```

Options:
- `--lines`: Number of log lines to generate (default: 1000000)
- `--output`: Output filename (default: logs.txt)

### Analyze Log File

Analyze a log file using multiple threads:

```bash
parallel-log-analyzer analyze --input logs.txt --threads 4
```

Options:
- `--input`: Input log filename (default: logs.txt)
- `--threads`: Number of threads to use (default: CPU count)

## Project Structure

```
parallel-log-analyzer/
├── src/
│   └── parallel_log_analyzer/
│       ├── __init__.py
│       └── cli.py          # Command-line interface
├── tests/                   # Unit tests
├── benchmarks/              # Performance benchmarking scripts
│   ├── benchmark_graph.py
│   └── compare_gil_graph.py
├── scripts/                 # Utility scripts
│   ├── generate_logs.py
│   ├── analyze_logs.py
│   └── benchmark_scaling.py
├── pyproject.toml          # Project configuration
├── requirements.txt        # Runtime dependencies
├── requirements-dev.txt    # Development dependencies
└── README.md              # This file
```

## Performance Analysis

This tool is designed to demonstrate:
- Threading performance with GIL constraints
- Scaling behavior under parallel workloads
- Comparison between traditional and GIL-free implementations

### Benchmark Results

The project includes performance comparisons between Python 3.10 (with GIL) and Python 3.13 (GIL-free):

![GIL vs GIL-Free Performance](benchmarks/gil_comparison_graph.png)

The graph shows execution time scaling as thread count increases from 1 to 32 threads, demonstrating the impact of GIL removal on multithreaded workloads.

See `benchmarks/` directory for detailed performance comparisons and benchmark scripts.

## Development

Run tests:

```bash
pytest
```

Code formatting:

```bash
black src/ tests/
```

Type checking:

```bash
mypy src/
```

Linting:

```bash
flake8 src/ tests/
```

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Author

Robert Amiryan
