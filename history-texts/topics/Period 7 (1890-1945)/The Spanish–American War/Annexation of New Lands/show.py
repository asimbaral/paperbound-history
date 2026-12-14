import sys
from pathlib import Path
base = Path("/root/paperbound-history/history-texts/book")
for arg in sys.argv[1:]:
    rel, spec = arg.split("::")
    lines = (base / rel).read_text(encoding="utf-8").splitlines()
    for n in spec.split(","):
        n = int(n)
        t = lines[n-1]
        print(f"[{rel.split('/')[-2][:12]}/{rel.split('/')[-2][:0]}{Path(rel).parent.name[:25]}:{n}] {t[:900]}")
