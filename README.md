# PreciosJustos

**ES** — Compara dos catálogos CSV propios y muestra diferencias de precio y stock por SKU, altas y bajas. Sin scrapear a nadie: tus archivos, tu control.
Sin nube, sin claves, sin dependencias: Python 3 stdlib, todo local.

**EN** — Compares two of your own CSV catalogs: price and stock differences per SKU, additions and removals. No scraping anyone: your files, your control.
No cloud, no API keys, no dependencies: Python 3 stdlib, fully local.

**IT** — Confronta due tuoi cataloghi CSV: differenze di prezzo e stock per SKU, aggiunte e rimozioni. Nessuno scraping: i tuoi file, il tuo controllo.
Nessun cloud, nessuna chiave, nessuna dipendenza: Python 3 stdlib, tutto in locale.

## Uso / Usage / Uso

```bash
pip install .
precios-justos examples/antes.csv examples/despues.csv
precios-justos antes.csv despues.csv --json
# sin instalar:
PYTHONPATH=src python3 -m preciosjustos examples/antes.csv examples/despues.csv
```

## Ejemplo / Example / Esempio

```text
- Cambios: 1  - Nuevos: 1  - Faltantes: 1  - Sin cambio: 1
- **A2** Leche: precio 2.0 → 2.5 (+25.0%), stock 5.0 → 0.0
- 🆕 nuevo: A4
- ❌ faltante: A3
```

Código de salida 1 si hay diferencias (útil en CI/agentes).

Tests: `python3 -m unittest discover -s tests`.

## Límites honestos / Honest limits / Limiti onesti

Compara por SKU exacto; si el proveedor cambia los códigos, hay que mapearlos antes. No entra a sitios de terceros.

Creado con ARTGA, el sistema multiagente de Gaston, dirigido por Muse.
Licencia MIT.
