"""Get the LEMON files used in this study.

For each file listed in data/sources.csv:
  1. keep the copy in data/raw if its checksum is right;
  2. otherwise copy it from an earlier LEMON download on this computer;
  3. otherwise download it from the official GWDG server.

Checksums are verified in all three cases, so a truncated or changed file
never reaches the analysis.

    python scripts/00_get_data.py
    python scripts/00_get_data.py --from "D:/data/MPI_LEMON_required"
    python scripts/00_get_data.py --download
"""
import argparse
import csv
import hashlib
import time
import zipfile
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
SOURCES = ROOT / "data" / "sources.csv"
ZIP_NAME = "MPI_LEMON_required_data.zip"

USUAL_PLACES = [
    Path.home() / "Downloads" / "LEMON_download_package" / "MPI_LEMON_required",
    Path.home() / "Downloads" / "MPI_LEMON_required",
    ROOT.parent / "MPI_LEMON_required",
]


def sha256(content):
    return hashlib.sha256(content).hexdigest()


def find_local_copy(path, checksum, places):
    """Return the file content from an earlier download, or None."""
    for place in places:
        archives = [place] if place.suffix.lower() == ".zip" else [place / ZIP_NAME]
        for candidate in (place / "raw" / path, place / path):
            if candidate.is_file():
                content = candidate.read_bytes()
                if sha256(content) == checksum:
                    return content
        for archive in archives:
            if archive.is_file():
                with zipfile.ZipFile(archive) as z:
                    if "raw/" + path in z.namelist():
                        content = z.read("raw/" + path)
                        if sha256(content) == checksum:
                            return content
    return None


def download(url, attempts=4):
    for attempt in range(1, attempts + 1):
        try:
            request = Request(url, headers={"User-Agent": "lemon-study-download"})
            with urlopen(request, timeout=60) as response:
                return response.read()
        except OSError as error:
            if attempt == attempts:
                raise SystemExit(f"Could not download {url}\n{error}\nRun the script again to resume.")
            time.sleep(2 * attempt)


def main():
    parser = argparse.ArgumentParser(description="Get the LEMON files used in this study.")
    parser.add_argument("--from", dest="source", type=Path,
                        help="folder or zip with an earlier LEMON download")
    parser.add_argument("--download", action="store_true",
                        help="ignore copies elsewhere on this computer and use the official server")
    args = parser.parse_args()
    if args.source and not args.source.exists():
        raise SystemExit(f"--from: {args.source} does not exist.")
    places = ([args.source] if args.source else []) + USUAL_PLACES
    if args.download:
        places = []

    with open(SOURCES, newline="", encoding="utf-8") as f:
        sources = list(csv.DictReader(f))

    counts = {"already here": 0, "copied": 0, "downloaded": 0}
    for row in sources:
        target = RAW / row["path"]
        if target.is_file() and sha256(target.read_bytes()) == row["sha256"]:
            counts["already here"] += 1
            continue

        content = find_local_copy(row["path"], row["sha256"], places)
        status = "copied"
        if content is None:
            content = download(row["url"])
            status = "downloaded"
            if sha256(content) != row["sha256"]:
                raise SystemExit(
                    f"{row['path']}: the downloaded file does not match the checksum in data/sources.csv.\n"
                    "The file on the server is not the version analysed here, or the transfer was altered."
                )
        target.parent.mkdir(parents=True, exist_ok=True)
        partial = target.with_name(target.name + ".part")
        partial.write_bytes(content)
        partial.replace(target)
        counts[status] += 1
        print(f"  {status}: {row['path']}")

    print(f"{len(sources)} files checked: " + ", ".join(f"{n} {what}" for what, n in counts.items()))


if __name__ == "__main__":
    main()
