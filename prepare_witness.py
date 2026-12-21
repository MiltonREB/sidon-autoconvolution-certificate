"""Install the published witness from a hash-pinned Zenodo ZIP or local copy."""
import argparse
import hashlib
import io
from pathlib import Path
import urllib.request
import zipfile

ZIP_SHA = "fd1e38107baefcc7ab73da5926b5a23ba660a3a39b3709e6c1598c9d4cd98664"
ZIP_SIZE = 22785650
WITNESS_SHA = "97a78255254baa5a5e20de57f4c330f2c3f839d5d7f86839e2da4539e07616df"
WITNESS_SIZE = 31666752
URL = "https://zenodo.org/records/25468938/files/Sidon_C1a_certificate_v1.zip?download=1"
DEST = Path(__file__).resolve().parent / "certificate"

def check(ok, why):
    if not ok:
        raise ValueError(why)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", nargs="?", type=Path,
                        help="Local copy of the exact Zenodo ZIP (optional)")
    args = parser.parse_args()
    if args.archive:
        check(args.archive.stat().st_size == ZIP_SIZE, "Archive length")
        raw = args.archive.read_bytes()
    else:
        request = urllib.request.Request(URL, headers={"User-Agent": "sidon-certificate-replay/1.0"})
        with urllib.request.urlopen(request, timeout=90) as response:
            raw = response.read(ZIP_SIZE + 1)
    check(len(raw) == ZIP_SIZE, "Archive length")
    check(hashlib.sha256(raw).hexdigest() == ZIP_SHA, "Archive SHA-256")
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        check(archive.testzip() is None, "ZIP CRC")
        names = archive.namelist()
        manifest = (DEST / "SHA256SUMS").read_text()
        entries = dict((name, digest) for digest, name in
                       (line.split("  ") for line in manifest.splitlines()))
        check(len(entries) == 14 and len(names) == 15
              and set(names) == set(entries) | {"SHA256SUMS"}, "ZIP membership")
        check(archive.read("SHA256SUMS") == (DEST / "SHA256SUMS").read_bytes(),
              "Manifest mismatch")
        for name, digest in entries.items():
            data = archive.read(name)
            check(hashlib.sha256(data).hexdigest() == digest, f"Hash mismatch: {name}")
            if name != "flex.u128le":
                check((DEST / name).read_bytes() == data, f"Repository differs: {name}")
        witness = archive.read("flex.u128le")
        check(len(witness) == WITNESS_SIZE and hashlib.sha256(witness).hexdigest() == WITNESS_SHA,
              "Witness length or SHA-256")
        (DEST / "flex.u128le").write_bytes(witness)
    print("PASS archived ZIP, 14 manifest entries, repository text files, witness SHA-256")

if __name__ == "__main__":
    main()
