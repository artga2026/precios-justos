"""PreciosJustos: compara dos catálogos CSV propios, sin scrapear nada."""
import csv, io, re

def parse_numero(s):
    s = (s or "").strip().replace("€", "").replace("$", "").strip()
    if not s:
        return None
    if re.fullmatch(r"-?\d{1,3}(\.\d{3})+(,\d+)?", s):
        s = s.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"-?\d+,\d+", s):
        s = s.replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None

def leer_catalogo(texto, clave="sku", precio="precio", stock="stock"):
    filas = list(csv.DictReader(io.StringIO(texto)))
    out = {}
    for f in filas:
        k = (f.get(clave) or "").strip()
        if k:
            out[k] = {"precio": parse_numero(f.get(precio)),
                      "stock": parse_numero(f.get(stock)),
                      "nombre": (f.get("nombre") or "").strip()}
    return out

def compare(antes_texto, despues_texto, **kw):
    antes, despues = leer_catalogo(antes_texto, **kw), leer_catalogo(despues_texto, **kw)
    cambios = []
    for sku in sorted(set(antes) & set(despues)):
        a, d = antes[sku], despues[sku]
        if a["precio"] != d["precio"] or a["stock"] != d["stock"]:
            pct = None
            if a["precio"] and d["precio"] is not None:
                pct = round((d["precio"] - a["precio"]) / a["precio"] * 100, 2)
            cambios.append({"sku": sku, "nombre": d["nombre"] or a["nombre"],
                            "precio_antes": a["precio"], "precio_despues": d["precio"],
                            "variacion_pct": pct,
                            "stock_antes": a["stock"], "stock_despues": d["stock"]})
    return {"cambios": cambios,
            "nuevos": sorted(set(despues) - set(antes)),
            "faltantes": sorted(set(antes) - set(despues)),
            "sin_cambio": len(set(antes) & set(despues)) - len(cambios)}

def render_markdown(r):
    out = [f"# Comparación de catálogos", "",
           f"- Cambios: {len(r['cambios'])}  - Nuevos: {len(r['nuevos'])}  - Faltantes: {len(r['faltantes'])}  - Sin cambio: {r['sin_cambio']}", ""]
    for c in r["cambios"]:
        pct = f" ({c['variacion_pct']:+}%)" if c["variacion_pct"] is not None else ""
        out.append(f"- **{c['sku']}** {c['nombre']}: precio {c['precio_antes']} → {c['precio_despues']}{pct}, stock {c['stock_antes']} → {c['stock_despues']}")
    for sku in r["nuevos"]:
        out.append(f"- 🆕 nuevo: {sku}")
    for sku in r["faltantes"]:
        out.append(f"- ❌ faltante: {sku}")
    return "\n".join(out)
