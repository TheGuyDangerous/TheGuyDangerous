import sys
from pathlib import Path

import merged
import showcase
import stats

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
for source in (merged, showcase, stats):
    for name, content in source.cards().items():
        (out / f"{name}.svg").write_text(content)
        print(name, len(content))
