import argparse, json, sys
from pathlib import Path
from .core import compare, render_markdown

def main(argv=None):
    p = argparse.ArgumentParser(prog="precios-justos",
        description="Compara dos catálogos CSV: precio/stock por SKU, altas y bajas.")
    p.add_argument("antes", help="catálogo anterior (CSV sku,nombre,precio,stock)")
    p.add_argument("despues", help="catálogo nuevo")
    p.add_argument("--json", action="store_true", help="salida JSON")
    a = p.parse_args(argv)
    r = compare(Path(a.antes).read_text(encoding="utf-8"),
                Path(a.despues).read_text(encoding="utf-8"))
    print(json.dumps(r, ensure_ascii=False, indent=2) if a.json else render_markdown(r))
    return 1 if (r["cambios"] or r["nuevos"] or r["faltantes"]) else 0

if __name__ == "__main__":
    sys.exit(main())
