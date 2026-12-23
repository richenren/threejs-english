import json
import time
from pathlib import Path

from deep_translator import MyMemoryTranslator

ROOT = Path(__file__).parent
tr = MyMemoryTranslator(source="en-GB", target="zh-CN")

for n in (38, 39):
    path = ROOT / f"done_{n:03d}.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    for w, blk in data.items():
        for e in blk["examples"]:
            en = e["en"]
            for attempt in range(5):
                try:
                    e["cn"] = tr.translate(en)
                    break
                except Exception:
                    time.sleep(2 + attempt)
            else:
                raise RuntimeError(f"failed: {en}")
            time.sleep(0.35)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("translated", path.name)
