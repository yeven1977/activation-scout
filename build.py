from pathlib import Path
import json
p=Path(__file__).parent
d=json.loads((p/"catalog.json").read_text())
s=(p/"template.html").read_text().replace("/*DATA*/",json.dumps(d,ensure_ascii=False).replace("<","\\u003c"))
(p/"index.html").write_text(s,encoding="utf-8")
