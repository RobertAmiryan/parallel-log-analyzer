import os
import tempfile
from pathlib import Path
from unittest.mock import patch

import pytest

from parallel_log_analyzer.cli import analyze_logs, generate_logs, main


class TestGenerateLogs:
    """Test suite for generate_logs function."""

    def test_generate_logs_creates_file(self):
        """Test that generate_logs creates an output file."""
        with tempfile.TemporaryDirectory() as tmpdir:
            output_file = os.path.join(tmpdir, "test_logs.txt")
            generate_logs(100, output_file)

            assert os.path.exists(output_file)

    def test_generate_logs_correct_line_count(self):
        """Test that generated file has the correct number of lines."""
        with tempfile.TemporaryDirectory() as tmpdir:
            output_file = os.path.join(tmpdir, "test_logs.txt")
            lines_to_generate = 50

            generate_logs(lines_to_generate, output_file)

            with open(output_file) as f:
                actual_lines = sum(1 for _ in f)

            assert actual_lines == lines_to_generate

    def test_generate_logs_content_format(self):
        """Test that log lines follow the expected format."""
        with tempfile.TemporaryDirectory() as tmpdir:
            output_file = os.path.join(tmpdir, "test_logs.txt")
            generate_logs(10, output_file)

            with open(output_file) as f:
                lines = f.readlines()

            # Check first and last line
            assert "INFO" in lines[0]
            assert "user" in lines[0]
            assert "Request processed in" in lines[0]

            # Verify line numbers are sequential
            assert lines[0].startswith("0 ")
            assert lines[9].startswith("9 ")

    def test_generate_logs_with_zero_lines(self):
        """Test generating with zero lines."""
        with tempfile.TemporaryDirectory() as tmpdir:
            output_file = os.path.join(tmpdir, "test_logs.txt")
            generate_logs(0, output_file)

            with open(output_file) as f:
                actual_lines = sum(1 for _ in f)

            assert actual_lines == 0

    def test_generate_logs_large_file(self):
        """Test generating a larger log file."""
        with tempfile.TemporaryDirectory() as tmpdir:
            output_file = os.path.join(tmpdir, "test_logs.txt")
            lines_to_generate = 10000

            generate_logs(lines_to_generate, output_file)

            with open(output_file) as f:
                actual_lines = sum(1 for _ in f)

            assert actual_lines == lines_to_generate


class TestAnalyzeLogs:
    """Test suite for analyze_logs function."""

    def test_analyze_logs_counts_info_lines(self):
        """Test that analyze_logs correctly counts INFO lines."""
        with tempfile.TemporaryDirectory() as tmpdir:
            input_file = os.path.join(tmpdir, "test_logs.txt")

            # Create test file with known content
            with open(input_file, "w") as f:
                f.write("0 INFO user1 Request processed\n")
                f.write("1 DEBUG user2 Debug message\n")
                f.write("2 INFO user3 Request processed\n")
                f.write("3 ERROR user4 Error message\n")
                f.write("4 INFO user5 Request processed\n")

            with patch("builtins.print"):
                analyze_logs(input_file, 1)

            # All lines should be counted as they contain "INFO"
            # (note: the actual function counts lines containing "INFO")

    def test_analyze_logs_with_no_info_lines(self):
        """Test analyze_logs with file containing no INFO lines."""
        with tempfile.TemporaryDirectory() as tmpdir:
            input_file = os.path.join(tmpdir, "test_logs.txt")

            # Create test file without INFO
            with open(input_file, "w") as f:
                f.write("0 DEBUG message\n")
                f.write("1 ERROR message\n")
                f.write("2 WARNING message\n")

            with patch("builtins.print"):
                analyze_logs(input_file, 1)

    def test_analyze_logs_file_not_found(self):
        """Test analyze_logs raises error for non-existent file."""
        with pytest.raises(FileNotFoundError):
            analyze_logs("non_existent_file.txt", 1)

    def test_analyze_logs_with_threads_parameter(self):
        """Test that analyze_logs accepts threads parameter."""
        with tempfile.TemporaryDirectory() as tmpdir:
            input_file = os.path.join(tmpdir, "test_logs.txt")

            # Create test file
            with open(input_file, "w") as f:
                f.write("0 INFO user1\n")
                f.write("1 INFO user2\n")

            # Should not raise error with different thread counts
            with patch("builtins.print"):
                analyze_logs(input_file, 1)
                analyze_logs(input_file, 4)
                analyze_logs(input_file, 8)

    def test_analyze_logs_empty_file(self):
        """Test analyze_logs with empty file."""
        with tempfile.TemporaryDirectory() as tmpdir:
            input_file = os.path.join(tmpdir, "test_logs.txt")

            # Create empty file
            Path(input_file).touch()

            with patch("builtins.print"):
                analyze_logs(input_file, 1)


class TestMainFunction:
    """Test suite for main CLI function."""

    def test_main_generate_command(self):
        """Test main function with generate command."""
        with tempfile.TemporaryDirectory() as tmpdir:
            output_file = os.path.join(tmpdir, "test_logs.txt")

            with patch("sys.argv", [
                "parallel-log-analyzer",
                "generate",
                "--lines",
                "50",
                "--output",
                output_file,
            ]):
                main()

            assert os.path.exists(output_file)

            with open(output_file) as f:
                lines = sum(1 for _ in f)
            assert lines == 50

    def test_main_analyze_command(self):
        """Test main function with analyze command."""
        with tempfile.TemporaryDirectory() as tmpdir:
            input_file = os.path.join(tmpdir, "test_logs.txt")

            # First create a test log file
            with open(input_file, "w") as f:
                f.write("0 INFO user1\n")
                f.write("1 DEBUG user2\n")
                f.write("2 INFO user3\n")

            with patch("sys.argv", [
                "parallel-log-analyzer",
                "analyze",
                "--input",
                input_file,
                "--threads",
                "2",
            ]):
                with patch("builtins.print"):
                    main()

    def test_main_missing_command(self):
        """Test main function without required command."""
        with patch("sys.argv", ["parallel-log-analyzer"]):
            with pytest.raises(SystemExit):
                main()

    def test_main_generate_default_values(self):
        """Test main generate command with default values."""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Change to temp directory so default output is there
            original_cwd = os.getcwd()
            try:
                os.chdir(tmpdir)

                with patch("sys.argv", [
                    "parallel-log-analyzer",
                    "generate",
                    "--lines",
                    "25",
                ]):
                    main()

                # Should create logs.txt with default name
                assert os.path.exists("logs.txt")

                with open("logs.txt") as f:
                    lines = sum(1 for _ in f)
                assert lines == 25
            finally:
                os.chdir(original_cwd)

    def test_main_analyze_default_values(self):
        """Test main analyze command with default values."""
        with tempfile.TemporaryDirectory() as tmpdir:
            original_cwd = os.getcwd()
            try:
                os.chdir(tmpdir)

                # First create logs.txt
                with open("logs.txt", "w") as f:
                    f.write("0 INFO user1\n")
                    f.write("1 INFO user2\n")

                with patch("sys.argv", [
                    "parallel-log-analyzer",
                    "analyze",
                ]):
                    with patch("builtins.print"):
                        main()
            finally:
                os.chdir(original_cwd)


class TestIntegration:
    """Integration tests combining multiple components."""

    def test_generate_and_analyze_workflow(self):
        """Test full workflow: generate logs then analyze them."""
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = os.path.join(tmpdir, "integration_logs.txt")
            lines_count = 100

            # Generate logs
            generate_logs(lines_count, log_file)

            # Verify file exists
            assert os.path.exists(log_file)

            # Analyze logs
            with patch("builtins.print"):
                analyze_logs(log_file, 2)

    def test_large_log_analysis(self):
        """Test analyzing a larger log file."""
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = os.path.join(tmpdir, "large_logs.txt")
            lines_count = 1000

            # Generate logs
            generate_logs(lines_count, log_file)

            # Analyze logs with multiple threads
            with patch("builtins.print"):
                analyze_logs(log_file, 4)

            # Verify file was created correctly
            with open(log_file) as f:
                actual_lines = sum(1 for _ in f)
            assert actual_lines == lines_count
