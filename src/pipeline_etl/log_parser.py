from collections import Counter
import os
import re
from pathlib import Path


LOG_PATTERN = re.compile(
    r'(?P<ip>\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}).*?"\s*(?P<status>\d{3})'
)


def stream_lines(file_path: Path):
    """Memory-efficient log file streamer using a generator.

        Reads a file line by line lazily to prevent loading large datasets
        directly into memory (RAM), ensuring O(1) space complexity.

        Args:
            file_path (Path): The absolute or relative Path object pointing to the
            log file.

        Yields:
            str: The next raw text line from the file.

        Raises:
            FileNotFoundError: If the specified log file does not exist at the given
            path.
        """
    if not file_path.exists():
        raise FileNotFoundError(f"⚠️ Log file does not exists in: {file_path}")

    with open(file_path, "r", encoding="utf-8", errors="ignore") as file:
        for line in file:
            yield line


def extract_server_errors(file_path: Path) -> Counter:
    """Parses the log stream to filter HTTP 500 internal server errors.

        Extracts offending IP addresses from the streaming log lines using a
        pre-compiled regular expression pattern, aggregating the occurrences
        efficiently via a native Hash Map representation.

        Args:
            file_path (Path): The Path object pointing to the target log file.

        Returns:
            Counter: A collections.Counter object mapping IP addresses (str) to
            their respective count of HTTP 500 status codes (int).
        """
    error_counter = Counter()

    for line in stream_lines(file_path):
        match = LOG_PATTERN.search(line)
        if match:
            data = match.groupdict()
            if data["status"] == "500":
                error_counter[data["ip"]] += 1

    return error_counter


if __name__ == "__main__":
    BASE_DIR = Path(__file__).resolve().parents[2]
    log_file = BASE_DIR / "data" / "raw" / "access_logs.txt"

    print("⏳ Analyzing access logs...")
    errors = extract_server_errors(log_file)
    print("✅ Analysis successfully finished.")
    print("\nResults (IPs with HTTP error code 500):", dict(errors))
