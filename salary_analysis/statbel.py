import argparse
import csv
import io
from urllib.request import urlopen

from .files import config, save_snapshot


def main():
    parser = argparse.ArgumentParser(description="Fetch Statbel's regional full-time wages.")
    parser.parse_args()
    name = "regional_monthly_earnings"
    settings = config("statbel")[name]
    url = settings["url"]

    try:
        with urlopen(url, timeout=settings["timeout"]) as response:
            raw = response.read()
        reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""))
        columns = {"Jaar": "year", "Gewest": "region", "Gemiddeld bruto maandloon": "value"}
        if not columns.keys() <= set(reader.fieldnames or []):
            raise ValueError("unexpected Statbel CSV columns")
        rows = [
            {"year": int(row["Jaar"]), "region": row["Gewest"],
             "value": float(row["Gemiddeld bruto maandloon"])}
            for row in reader
        ]
        if not rows:
            raise ValueError("the download contains no observations")
        path = save_snapshot("statbel", name, "csv", raw, rows, url, list(columns.values()))
    except (OSError, ValueError, TypeError, csv.Error) as error:
        parser.exit(1, f"{name}: {error}\n")
    print(path)


if __name__ == "__main__":
    main()
