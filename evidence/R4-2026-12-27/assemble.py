"""Reassemble the public R4 archive. Python 3.9+, standard library. MIT."""
from pathlib import Path
from hashlib import sha256
import zipfile
root = Path(__file__).resolve().parent
def checked(path, digest):
    data = path.read_bytes()
    if sha256(data).hexdigest() != digest:
        raise SystemExit(f'SHA-256 mismatch for {path.name}')
    return data

chunks = []
for i, line in enumerate((root/'SHA256_PARTS.txt').read_text().splitlines()):
    h, name = line.split('  ', 1)
    if name != f'parts/C1a_R4_evidence.zip.{i:02d}':
        raise SystemExit('Unexpected part name')
    chunks.append(checked(root/name, h))
archive = b''.join(chunks)
digest = 'c3b5edd470ef114d4e1812fdc9db5abd59a377fff82ccc37f656b0768a0cf6a7'
if len(chunks) != 4 or sha256(archive).hexdigest() != digest:
    raise SystemExit('Invalid archive, no file written')
target = root / 'C1a_R4_evidence.zip'
if target.exists():
    checked(target, digest)
else:
    with target.open('xb') as f:
        f.write(archive)
with zipfile.ZipFile(target) as z:
    if z.testzip() is not None:
        raise SystemExit('ZIP integrity check failed')
print('OK', target.name, digest)
