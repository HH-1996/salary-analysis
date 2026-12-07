import argparse
import json
from math import prod
from urllib.parse import urlencode
from urllib.request import urlopen

from .files import config, save_snapshot


def observations(dataset):
    dimensions = dataset["id"]
    sizes = dataset["size"]
    categories = []
    for dimension in dimensions:
        index = dataset["dimension"][dimension]["category"]["index"]
        categories.append(sorted(index, key=index.get) if isinstance(index, dict) else index)

    def indexed(entries):
        if isinstance(entries, list):
            return {i: value for i, value in enumerate(entries) if value is not None}
        return {int(i): value for i, value in entries.items()}

    values = indexed(dataset["value"])
    statuses = dataset.get("status", {})
    default_status = statuses if isinstance(statuses, str) else ""
    statuses = {} if isinstance(statuses, str) else indexed(statuses)
    strides = [prod(sizes[i + 1:]) for i in range(len(sizes))]

    for index in sorted(values.keys() | statuses.keys()):
        row = {
            dimension: codes[index // stride % size]
            for dimension, codes, stride, size in zip(dimensions, categories, strides, sizes)
        }
        yield {**row, "value": values.get(index), "status": statuses.get(index, default_status)}


def main():
    settings = config("eurostat")
    datasets = settings["datasets"]
    parser = argparse.ArgumentParser(description="Fetch configured Eurostat datasets.")
    parser.add_argument("datasets", nargs="+", choices=list(datasets))
    args = parser.parse_args()
    api = settings["api"]

    for name in args.datasets:
        entry = datasets[name]
        filters = urlencode({"lang": api["language"], **entry["filters"]}, doseq=True)
        url = f"{api['base_url']}/{entry['code']}?{filters}"
        try:
            with urlopen(url, timeout=api["timeout"]) as response:
                raw = response.read()
            dataset = json.loads(raw)
            rows = list(observations(dataset))
            if not any(row["value"] is not None for row in rows):
                raise ValueError("the query returned no numeric observations")
            path = save_snapshot(
                "eurostat", name, "json", raw, rows, url, [*dataset["id"], "value", "status"]
            )
        except (OSError, ValueError, KeyError) as error:
            parser.exit(1, f"{name} ({entry['code']}): {error}\n")
        print(path)


if __name__ == "__main__":
    main()
