"""Выводит заявки в очереди, сохраняя порядок регистрации."""

import argparse
import csv
from pathlib import Path


def queued_requests(source):
    with source.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        required = {"request_id", "reader_id", "title", "status"}
        if not required.issubset(rows.fieldnames or []):
            raise ValueError("Файл не содержит всех необходимых столбцов")
        for row in rows:
            if row["status"] == "queued":
                yield row


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, nargs="?", default=Path(__file__).with_name("requests.csv"))
    options = parser.parse_args()
    try:
        for request in queued_requests(options.source):
            print(f"{request['request_id']}\t{request['reader_id']}\t{request['title']}")
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")
