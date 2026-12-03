import csv
from collections import Counter
from pathlib import Path
import re

# Matches lines like: 2026-12-02 09:15:01 | ERROR | auth_service | Token expired
LOG_PATTERN = re.compile(
    r"^(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\s*\|\s*"
    r"(?P<level>INFO|WARNING|ERROR|CRITICAL)\s*\|\s*"
    r"(?P<service>[a-zA-Z0-9_-]+)\s*\|\s*"
    r"(?P<message>.+)$"
)


def parse_log_file(log_path: Path, error_log_path: Path) -> tuple[Counter, dict[str, Counter], int]:
    """Stream a log file safely, record malformed lines, and return stats."""
    level_counts: Counter[str] = Counter()
    service_errors: dict[str, Counter[str]] = {}
    skipped_lines = 0

    with log_path.open("r", encoding="utf-8", errors="replace") as infile, \
         error_log_path.open("w", encoding="utf-8") as badfile:

        for line_num, raw_line in enumerate(infile, start=1):
            line = raw_line.strip()
            if not line:
                continue

            match = LOG_PATTERN.match(line)
            if not match:
                skipped_lines += 1
                badfile.write(f"Line {line_num}: {raw_line}")
                continue

            level = match.group("level")
            service = match.group("service")
            level_counts[level] += 1

            if level in {"ERROR", "CRITICAL"}:
                service_errors.setdefault(service, Counter())[level] += 1

    return level_counts, service_errors, skipped_lines


def write_summary_csv(
    output_csv: Path,
    level_counts: Counter,
    service_errors: dict[str, Counter],
) -> None:
    """Write aggregated log counts and per-service error breakdowns to CSV."""
    output_csv.parent.mkdir(parents=True, exist_ok=True)

    with output_csv.open("w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)

        # Section 1: Overall log levels
        writer.writerow(["Section", "Key", "Count"])
        for level in ("INFO", "WARNING", "ERROR", "CRITICAL"):
            writer.writerow(["Log Level", level, level_counts[level]])

        writer.writerow([])  # Blank separator row

        # Section 2: Errors/Critical issues by service
        writer.writerow(["Service", "ERROR", "CRITICAL"])
        for service in sorted(service_errors):
            counts = service_errors[service]
            writer.writerow([service, counts["ERROR"], counts["CRITICAL"]])

def create_sample_log(log_path: Path) -> None:
    """Create a sample log file if one does not already exist."""
    if log_path.exists():
        return

    sample_entries = [
        "2026-12-02 09:00:10 | INFO | payments_api | UPI webhook received\n",
        "2026-12-02 09:01:22 | WARNING | payments_api | Gateway response took 1.8s\n",
        "2026-12-02 09:02:05 | ERROR | auth_service | JWT signature invalid\n",
        "2026-12-02 09:03:11 | CRITICAL | db_pool | Primary connection pool exhausted\n",
        "CORRUPTED ENTRY WITHOUT PIPES OR LEVEL\n",
        "2026-12-02 09:04:45 | ERROR | payments_api | Timeout from bank switch\n",
    ]
    log_path.write_text("".join(sample_entries), encoding="utf-8")
    
    
def main() -> None:
    base_dir = Path("logs_workspace")
    base_dir.mkdir(exist_ok=True)

    input_log = base_dir / "app.log"
    malformed_log = base_dir / "malformed_lines.txt"
    summary_csv = base_dir / "log_summary.csv"

    create_sample_log(input_log)

    try:
        level_counts, service_errors, skipped = parse_log_file(input_log, malformed_log)
        write_summary_csv(summary_csv, level_counts, service_errors)
    except OSError as exc:
        print(f"File operation failed: {exc}")
        return

    print(f"Done. Skipped {skipped} malformed line(s) -> {malformed_log}")
    print(f"Summary report written to -> {summary_csv}")


if __name__ == "__main__":
    main()