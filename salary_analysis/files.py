import csv
import io
from datetime import datetime, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile

import yaml

ROOT = Path(__file__).resolve().parents[1]
LOCAL = ROOT / "local"


def config(name):
    with (ROOT / "config" / f"{name}.yaml").open(encoding="utf-8") as file:
        return yaml.safe_load(file)


def save(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as file:
        temporary = Path(file.name)
        try:
            file.write(content)
            file.close()
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)


def save_snapshot(source, name, extension, raw, rows, url, fields):
    destination = LOCAL / "data" / source
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=[*fields, "source_url", "retrieved_at"])
    writer.writeheader()
    retrieved_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    for row in rows:
        writer.writerow({**row, "source_url": url, "retrieved_at": retrieved_at})

    save(destination / "raw" / f"{name}.{extension}", raw)
    path = destination / f"{name}.csv"
    save(path, buffer.getvalue().encode("utf-8"))
    return path
