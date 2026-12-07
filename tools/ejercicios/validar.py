"""Valida ejercicios/datos/*.json y muestra el reparto.

Uso: python tools/ejercicios/validar.py
"""
import collections
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TIPOS = {"salida", "rendimiento", "bug", "seguridad", "concurrencia", "diseño", "tipos"}
NIVELES = {"Junior", "Mid", "Senior"}
CAMPOS = ["id", "lang", "tipo", "nivel", "titulo", "pregunta", "codigo", "opciones", "correcta", "explicacion", "tema"]

items, errores = [], []
for f in sorted((ROOT / "ejercicios" / "datos").glob("*.json")):
    for e in json.loads(f.read_text(encoding="utf-8")):
        e["_archivo"] = f.name
        items.append(e)

ids = collections.Counter(e.get("id") for e in items)
for e in items:
    i = e.get("id", "?")
    for c in CAMPOS:
        if c not in e:
            errores.append(f"{i}: falta el campo {c}")
    if ids[i] > 1:
        errores.append(f"{i}: id repetido")
    if e.get("tipo") not in TIPOS:
        errores.append(f"{i}: tipo desconocido {e.get('tipo')}")
    if e.get("nivel") not in NIVELES:
        errores.append(f"{i}: nivel desconocido {e.get('nivel')}")
    ops = e.get("opciones", [])
    if len(ops) != 4 or len(set(ops)) != 4:
        errores.append(f"{i}: tiene que tener 4 opciones distintas")
    if not isinstance(e.get("correcta"), int) or not 0 <= e["correcta"] <= 3:
        errores.append(f"{i}: correcta fuera de rango")
    lines = e.get("codigo", "").count("\n") + 1
    if not 3 <= lines <= 30:
        errores.append(f"{i}: el código tiene {lines} líneas")
    if e.get("tema") and not (ROOT / e["tema"]).exists():
        errores.append(f"{i}: el tema {e['tema']} no existe")

print(f"{len(items)} ejercicios")
for campo in ("lang", "tipo", "nivel", "correcta"):
    c = collections.Counter(e.get(campo) for e in items)
    print(f"  {campo}: " + ", ".join(f"{k}={v}" for k, v in sorted(c.items(), key=lambda x: str(x[0]))))
if errores:
    print("\nERRORES:")
    print("\n".join("  " + x for x in errores))
    sys.exit(1)
print("OK")
