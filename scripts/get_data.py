"""Download the project data into data/raw/ (which git ignores).

Use this when your data are large (over 50 MB must not be committed) or when
the licence asks you to point to the original rather than copy it. Run it from
the top folder of your copy. Record the source in data/README.md.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"

# TODO: the address of each file you need, copied from the dataset's own page.
SOURCES = {
    # "file_name.csv": "https://...",
}


def download(url, dest):
    """TODO: fetch url into dest with urllib.request (standard library).

    Skip the download if dest already exists, so reruns are quick. Print the
    file size when done. If the source gives a checksum, check it here.
    Lesson 7 shows how to handle a failed download with a clear error.
    """


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    # TODO: download each file in SOURCES, then unzip it if needed (zipfile).


if __name__ == "__main__":
    main()
