"""Download files of a Zenodo record into the project's shared/data/ folder.

Run it in a terminal from the project folder, for example:

    python shared/code/fetch_record.py 18300074 --list
    python shared/code/fetch_record.py 18300074 --file jnpl3.pg_matrix.tsv

Each file is checked against the MD5 checksum that the record gives, and saved only if it
matches, in shared/data/zenodo-<record>/raw/. A file that is already there is checked, not
downloaded again. The folder gets a README.md with the record's title, DOI, creators and
licence, so that every experiment that uses the files can credit them.

Uses the Python standard library only.
"""

import argparse
import hashlib
import json
import urllib.request
from pathlib import Path

# The project's shared/data/ folder: this file is in shared/code/
SHARED_DATA = Path(__file__).resolve().parent.parent / "data"
API = "https://zenodo.org/api/records/"
TIMEOUT = 60  # seconds without an answer


def get_record(record_id):
    """Ask Zenodo for a record and return its answer as a dictionary."""
    with urllib.request.urlopen(API + record_id, timeout=TIMEOUT) as response:
        return json.load(response)


def md5_of(path):
    """Return the MD5 checksum of the file at `path`."""
    return hashlib.md5(path.read_bytes()).hexdigest()


def fetch(file, folder):
    """Download one file of a record into `folder`, unless it is there already.

    `file` is one entry of the record's list "files". Returns "present", "downloaded" or
    "checksum mismatch, not saved".
    """
    target = folder / file["key"]
    expected = file["checksum"].removeprefix("md5:")
    if target.exists():
        return "present" if md5_of(target) == expected else "present, but its checksum does not match"
    with urllib.request.urlopen(file["links"]["self"], timeout=TIMEOUT) as response:
        content = response.read()
    if hashlib.md5(content).hexdigest() != expected:
        return "checksum mismatch, not saved"
    target.write_bytes(content)
    return "downloaded"


def write_readme(record, folder):
    """Write README.md with the record's title, DOI, creators and licence into `folder`."""
    metadata = record["metadata"]
    creators = "; ".join(creator["name"] for creator in metadata["creators"])
    licence = metadata.get("license", {}).get("id", "not stated")
    files = "\n".join(f"- `{file['key']}`, {file['checksum']}" for file in record["files"])
    (folder / "README.md").write_text(
        f"# {metadata['title']}\n\n"
        f"Downloaded with `shared/code/fetch_record.py` from Zenodo record {record['id']}.\n\n"
        f"- DOI: <https://doi.org/{record['doi']}>\n"
        f"- Creators: {creators}\n"
        f"- Licence: {licence}\n"
        f"- Published: {metadata['publication_date']}\n\n"
        f"Files in the record:\n\n{files}\n",
        encoding="utf-8")


def main():
    # The command-line options. argparse builds the text of --help from the help strings.
    parser = argparse.ArgumentParser(
        description="Download files of a Zenodo record into shared/data/zenodo-<record>/raw/.")
    parser.add_argument("record_id", help="the number of the Zenodo record, for example 18300074")
    parser.add_argument("--file", help="download only this file of the record (default: all files)")
    parser.add_argument("--list", action="store_true",
                        help="only list the record's files, download nothing")
    args = parser.parse_args()

    record = get_record(args.record_id)
    files = record["files"]

    if args.list:
        print(record["metadata"]["title"])
        for file in files:
            print(f"  {file['key']}  {file['size']} bytes  {file['checksum']}")
        return

    if args.file is not None:
        files = [file for file in files if file["key"] == args.file]
        if not files:
            parser.error(f"record {args.record_id} has no file {args.file}. "
                         "Run the script with --list to see its files.")

    folder = SHARED_DATA / f"zenodo-{args.record_id}"
    (folder / "raw").mkdir(parents=True, exist_ok=True)
    for file in files:
        print(f"{file['key']}: {fetch(file, folder / 'raw')}")
    write_readme(record, folder)
    print(f"Files and README.md are in {folder.relative_to(SHARED_DATA.parent.parent)}")


# Runs main() only when the file is run as a script, not when another file imports it
if __name__ == "__main__":
    main()
