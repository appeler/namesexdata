"""Build the namesexdata aggregate files from pinned source snapshots."""

import argparse
import csv
import gzip
import hashlib
import io
import json
import subprocess
import tempfile
import unicodedata
from collections import defaultdict
from pathlib import Path

import pyarrow as pa
import pyarrow.csv as pacsv
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data-raw"
REVISION = "72d5ec16d3ede38e3627504a108b69ffd114c813"
INDIA_FILE = "naampy_v2_1k_global_binary.parquet"
INDIA_SHA = "bbf67a2d468eac870bc9264704db6afb4ccfb6c4b28c6a1ca60c274038f11cc9"
BR_SHA = "1833cf0a2ea2d081ac14b1752355faa43e5d0474da8f3ec0122a9a9455feb90c"
SE_SHA = "1ca9c3008bad7da1565d6f6f493fffc2bf67c1d7a377adfa0b760c562474f873"
SCHEMA = pa.schema(
    [
        ("source", pa.string()),
        ("country", pa.string()),
        ("election_year", pa.int32()),
        ("first_name", pa.string()),
        ("name_key", pa.string()),
        ("female", pa.int32()),
        ("male", pa.int32()),
        ("female_male_total", pa.int32()),
        ("unknown", pa.int32()),
        ("total", pa.int32()),
    ]
)
BRAZIL_TOTALS = {
    1998: 15178,
    2000: 383740,
    2002: 19901,
    2004: 401789,
    2006: 20790,
    2008: 384532,
    2010: 22577,
    2012: 483643,
    2014: 26224,
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verified_files(directory, pattern, expected):
    paths = sorted(directory.rglob(pattern))
    checksum_list = "".join(
        f"{digest(path)}  {path.relative_to(directory).as_posix()}\n"
        for path in paths
    )
    if hashlib.sha256(checksum_list.encode()).hexdigest() != expected:
        raise ValueError(f"Source snapshot changed in {directory}")
    return paths


def source_rows(paths):
    for path in paths:
        with path.open(encoding="latin-1", newline="") as handle:
            for record in csv.reader(handle, delimiter=";"):
                yield path, record


def brazil():
    paths = verified_files(SOURCE / "br/data/rawData", "*.txt", BR_SHA)
    counts = defaultdict(lambda: [0, 0, 0])
    for path, row in source_rows(paths):
        if row[2] == "ano_eleicao":
            continue
        year = int(row[2])
        if year != int(path.parent.name):
            raise ValueError(f"Unexpected election year in {path.name}")
        # Municipal and general layouts differ. Some malformed municipal rows
        # shift the sex label left. A later birthplace can repeat MASCULINO.
        label = next(
            (v for v in row[20:] if v in {"FEMININO", "MASCULINO"}), None
        )
        name = row[10].partition(" ")[0]
        counts[year, name][
            {"FEMININO": 0, "MASCULINO": 1, None: 2}[label]
        ] += 1
    annual = defaultdict(int)
    for (year, _), values in counts.items():
        annual[year] += sum(values)
    if annual != BRAZIL_TOTALS:
        raise ValueError(f"Brazil election totals changed: {annual}")
    return counts


def sweden():
    paths = verified_files(SOURCE / "se/data-raw", "*.skv", SE_SHA)
    counts = defaultdict(lambda: [0, 0, 0])
    for _, row in source_rows(paths):
        # These three files have no header and variable numbers of fields.
        name = row[-4].partition(" ")[0]
        counts[2010, name][{"K": 0, "M": 1}[row[-2]]] += 1
    return counts


def india(path):
    if digest(path) != INDIA_SHA:
        raise ValueError("Naampy lookup SHA-256 mismatch")
    rows = pq.read_table(path).to_pylist()
    counts = {}
    for row in rows:
        name = row["normalized_name"]
        female = row["female_label_record_count"]
        male = row["male_label_record_count"]
        if (
            (None, name) in counts
            or min(female, male) < 0
            or female + male < 1000
        ):
            raise ValueError("Invalid Naampy lookup row")
        counts[None, name] = (female, male, None)
    if len(counts) != 40581:
        raise ValueError("Incomplete Naampy lookup")
    return counts


def records(source, country, counts):
    for (year, name), (female, male, unknown) in sorted(counts.items()):
        if not name.strip():
            raise ValueError(f"Blank first name in {source}")
        key = unicodedata.normalize("NFC", name.strip().casefold())
        female_male_total = female + male
        total = None if unknown is None else female_male_total + unknown
        yield (
            source,
            country,
            year,
            name,
            key,
            female,
            male,
            female_male_total,
            unknown,
            total,
        )


def build(india_path, output):
    sources = [
        ("tse_candidates", "BR", brazil(), (412309, 1345520, 545)),
        ("val_candidate_lists", "SE", sweden(), (84270, 114272, 0)),
        (
            "naampy_rolls",
            "IN",
            india(india_path),
            (226897655, 248644134, None),
        ),
    ]
    rows = []
    for source, country, counts, expected in sources:
        observed = tuple(
            sum(v[i] for v in counts.values()) if n is not None else None
            for i, n in enumerate(expected)
        )
        if observed != expected:
            raise ValueError(f"{source}: expected {expected}, got {observed}")
        print(f"{source}: {len(counts):,} rows, label counts {observed}")
        rows.extend(records(source, country, counts))
    table = pa.Table.from_arrays(
        [
            pa.array(col, type=field.type)
            for col, field in zip(zip(*rows), SCHEMA)
        ],
        schema=SCHEMA,
    )
    parquet = output / "name_sex_counts.parquet"
    csv_gz = output / "name_sex_counts.csv.gz"
    pq.write_table(table, parquet, compression="zstd")
    with csv_gz.open("wb") as handle, gzip.GzipFile(
        filename="", mode="wb", fileobj=handle, mtime=0
    ) as zipped, io.TextIOWrapper(
        zipped, encoding="utf8", newline=""
    ) as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(SCHEMA.names)
        writer.writerows(rows)
    options = pacsv.ConvertOptions(column_types=SCHEMA, null_values=[""])
    if not table.equals(pq.read_table(parquet)) or not table.equals(
        pacsv.read_csv(csv_gz, convert_options=options)
    ):
        raise ValueError("Output round-trip mismatch")
    r_data = output / "name_sex_counts.rda"
    subprocess.run(
        ["Rscript", SOURCE / "release/build_r_data.R", csv_gz, r_data],
        check=True,
    )
    manifest = {
        "schema_version": 1,
        "data_version": "0.2.0",
        "row_count": table.num_rows,
        "source_snapshot_sha256": {
            "BR": BR_SHA,
            "SE": SE_SHA,
            "IN": INDIA_SHA,
        },
        "naampy_revision": REVISION,
        "pyarrow_version": pa.__version__,
        "files": {f.name: digest(f) for f in [csv_gz, parquet, r_data]},
    }
    (output / "manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--india-parquet", type=Path, help="Offline copy of the pinned lookup"
    )
    parser.add_argument("--output", type=Path, default=ROOT / "release")
    parser.add_argument("--r-data-dir", type=Path, default=ROOT / "data")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    args.r_data_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=args.output) as work:
        work = Path(work)
        india_path = args.india_parquet
        if india_path is None:
            india_path = work / INDIA_FILE
            base = "https://huggingface.co/gojiberries/naampy/resolve"
            url = f"{base}/{REVISION}/{INDIA_FILE}"
            subprocess.run(
                ["curl", "-fsSL", "--retry", "3", url, "-o", india_path],
                check=True,
            )
        build(india_path, work)
        (work / "name_sex_counts.rda").replace(
            args.r_data_dir / "name_sex_counts.rda"
        )
        for name in [
            "name_sex_counts.parquet",
            "name_sex_counts.csv.gz",
            "manifest.json",
        ]:
            (work / name).replace(args.output / name)


if __name__ == "__main__":
    main()
