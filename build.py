#!/usr/bin/env python3
"""Genera dist/generador_archivos.html a partir de src/, plantillas/, prompts/ y config/.
Uso:  python build.py
"""
import base64, json
from pathlib import Path

ROOT = Path(__file__).parent
rd = lambda p: (ROOT / p).read_text(encoding="utf-8-sig")
b64 = lambda p: base64.b64encode((ROOT / p).read_bytes()).decode()

CASOS = ["viaje", "proformas"]  # una carpeta por caso dentro de plantillas/

data = {
    "c": {
        c: {
            "rp": b64(f"plantillas/{c}/RP.docx"),
            "te": b64(f"plantillas/{c}/TE.docx"),
            "sp": rd(f"plantillas/{c}/SOURCE_PROCEDURE.txt").replace("\r", ""),
            "wiki": rd(f"plantillas/{c}/WIKI.md").replace("\r", ""),
        }
        for c in CASOS
    },
    "bk1": rd("prompts/respaldo_sql_csv.md"),
    "agent": rd("prompts/respaldo_evidencia_fotografica.md"),
    "people": json.loads(rd("config/perfiles.json")),
}
js = rd("vendor/jszip.min.js")
assert "</script" not in js.lower()
payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")

html = rd("src/index.template.html")
html = html.replace("__JSZIP__", js).replace("__DATA__", payload)

out = ROOT / "dist" / "generador_archivos.html"
out.parent.mkdir(exist_ok=True)
out.write_text(html, encoding="utf-8")
print(f"OK -> {out} ({out.stat().st_size // 1024} KB)")
