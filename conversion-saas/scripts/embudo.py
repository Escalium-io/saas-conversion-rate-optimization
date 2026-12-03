#!/usr/bin/env python3
"""Embudo registro -> pago por fuente y cohorte, y tamaño de muestra. Solo librería estándar."""
import argparse, csv, math, sys
from collections import defaultdict
from datetime import date, timedelta

PASOS = [("fecha_activacion", "activado"), ("fecha_paywall", "paywall"),
         ("fecha_checkout", "checkout"), ("fecha_pago", "pago")]

def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    m = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - m), min(1.0, c + m))

def muestra(p1, p2):
    """Usuarios por variante (95 % confianza bilateral, 80 % potencia)."""
    pm = (p1 + p2) / 2
    a = 1.959964 * math.sqrt(2 * pm * (1 - pm))
    b = 0.841621 * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))
    return math.ceil((a + b) ** 2 / (p1 - p2) ** 2)

def fecha(s):
    s = (s or "").strip()
    return date.fromisoformat(s[:10]) if s else None

def informe(titulo, filas, ventana):
    n = len(filas)
    print(f"\n## {titulo} (n={n})")
    cuenta = []
    for col, nombre in PASOS:
        k = 0
        for r in filas:
            f = fecha(r.get(col))
            if f and 0 <= (f - fecha(r["fecha_registro"])).days <= ventana:
                k += 1
        cuenta.append((nombre, k))
        lo, hi = wilson(k, n)
        print(f"  {nombre:<9} {k:>6}  {k/n:6.1%}  (IC95 {lo:.1%}-{hi:.1%})")
    previo, perdidas = ("registro", n), []
    for nombre, k in cuenta:
        perdidas.append((previo[1] - k, previo[0], nombre))
        previo = (nombre, k)
    p, a, b = max(perdidas)
    print(f"  Mayor pérdida en usuarios: {a} -> {b} ({p})")
    if n < 100:
        print("  AVISO: menos de 100 registros, no sacar conclusiones.")

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("csv", nargs="?")
    ap.add_argument("--ventana", type=int, default=30)
    ap.add_argument("--hoy", help="AAAA-MM-DD")
    ap.add_argument("--muestra", nargs=2, type=float, metavar=("ACTUAL", "OBJETIVO"))
    a = ap.parse_args()
    if a.muestra:
        p1, p2 = a.muestra
        if not (0 < p1 < 1 and 0 < p2 < 1 and p1 != p2):
            ap.error("usar proporciones distintas entre 0 y 1, ej. 0.02 0.04")
        print(f"{muestra(p1, p2)} usuarios por variante para distinguir {p1:.1%} de {p2:.1%}")
        return
    if not a.csv:
        ap.error("falta el CSV o --muestra")
    with open(a.csv, newline="", encoding="utf-8-sig") as fh:
        filas = list(csv.DictReader(fh))
    faltan = {"user_id", "fecha_registro", "fuente", *[c for c, _ in PASOS]} - set(filas[0] if filas else [])
    if faltan:
        sys.exit(f"CSV vacío o sin columnas: {', '.join(sorted(faltan))}")
    unicos = {r["user_id"]: r for r in filas}
    if len(unicos) != len(filas):
        print(f"AVISO: {len(filas)-len(unicos)} user_id duplicados ignorados")
    hoy = fecha(a.hoy) or date.today()
    maduras = [r for r in unicos.values() if fecha(r["fecha_registro"]) <= hoy - timedelta(days=a.ventana)]
    print(f"Usuarios: {len(unicos)} | maduros (>= {a.ventana} días): {len(maduras)}")
    if not maduras:
        sys.exit("No hay cohortes maduras todavía.")
    informe("Total", maduras, a.ventana)
    for titulo, clave in (("Fuente", lambda r: r["fuente"].strip() or "(sin dato)"),
                          ("Cohorte", lambda r: r["fecha_registro"][:7])):
        grupos = defaultdict(list)
        for r in maduras:
            grupos[clave(r)].append(r)
        for g in sorted(grupos):
            informe(f"{titulo}: {g}", grupos[g], a.ventana)

if __name__ == "__main__":
    main()
