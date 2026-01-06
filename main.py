from collections import Counter
from datetime import datetime
from pathlib import Path

from dateutil.parser import parse
from pydantic import BaseModel
from rich.console import Console
from rich.table import Table


class LogEntry(BaseModel):
    timestamp: datetime
    level: str
    user: str
    action: str


def parse_log_line(line: str) -> LogEntry:
    parts = line.strip().split()
    timestamp = parse(f"{parts[0]} {parts[1]}")
    level = parts[2]

    fields = dict(p.split("=") for p in parts[3:])
    return LogEntry(
        timestamp=timestamp,
        level=level,
        user=fields["user"],
        action=fields["action"],
    )


def main():
    log_path = Path("sample.log")
    entries = [parse_log_line(line) for line in log_path.read_text().splitlines()]

    level_counts = Counter(e.level for e in entries)
    user_counts = Counter(e.user for e in entries)

    console = Console()
    table = Table(title="Offline Log Analysis")

    table.add_column("Metric", style="cyan")
    table.add_column("Value", justify="right")

    for level, count in level_counts.items():
        table.add_row(f"Events ({level})", str(count))

    for user, count in user_counts.items():
        table.add_row(f"Events by {user}", str(count))

    console.print(table)


if __name__ == "__main__":
    main()
