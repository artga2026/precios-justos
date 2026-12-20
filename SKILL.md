# PreciosJustos — skill para agentes

## Cuándo
- El usuario tiene dos versiones de un catálogo y quiere saber qué cambió.
- Antes de actualizar precios/stock en una tienda.

## Cómo
1. Ejecutá: `PYTHONPATH=src python3 -m preciosjustos antes.csv despues.csv`
2. Reportá cambios con variación %, nuevos y faltantes.
3. Nunca scrapees catálogos ajenos con esta skill: solo archivos del usuario.

Sin nube, sin claves, sin enviar datos fuera de la máquina.
