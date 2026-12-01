"""Cálculos de verificación de un informe (sin adivinar: todo entra por argumentos y sale explicado).

Subcomandos:
  fecha    --fin-periodo AAAA-MM-DD --pago-ss AAAA-MM-DD [--firma AAAA-MM-DD]
           Regla: fecha de firma ≥ máx(fin del período, pago de la seguridad social) + 1 día.
  avance   --total VALOR_TOTAL --actas V1 V2 ... [--porcentaje-declarado 81.82] [--saldo-declarado N]
           Acumulado, porcentaje (2 decimales) y saldo. Con adición, --total es el valor total CON la adición.
  ss       --valor-mensual N --riesgo I|II|III|IV|V [--smmlv 1750905] [--pagado N]
           IBC = 40 % del valor mensual, nunca menor a 1 SMMLV; pensión 16 %, salud 12,5 %, ARL según nivel.
  periodos --inicio AAAA-MM-DD --fin AAAA-MM-DD --mensual N [--total N]
           Mapa de períodos mes a mes. Con --total, el último acta = total − actas anteriores (lo exacto).
Montos en pesos, sin puntos ni signos (p. ej. 3300000).
"""
from __future__ import annotations

import argparse
import calendar
import datetime as dt
import sys

ARL = {"I": 0.522, "II": 1.044, "III": 2.436, "IV": 4.35, "V": 6.96}
SMMLV_2026 = 1_750_905


def pesos(valor: float) -> str:
    return "$" + f"{round(valor):,}".replace(",", ".")


def fecha(a: argparse.Namespace) -> int:
    fin, pago = dt.date.fromisoformat(a.fin_periodo), dt.date.fromisoformat(a.pago_ss)
    minimo = max(fin, pago) + dt.timedelta(days=1)
    print(f"Fin del período {fin} · pago de la SS {pago} → fecha mínima de firma {minimo}")
    if a.firma:
        firma = dt.date.fromisoformat(a.firma)
        ok = firma >= minimo
        print(f"Fecha de firma del informe {firma}: {'CUMPLE' if ok else 'NO CUMPLE (SIIF/SECOP la devuelven)'}")
        return 0 if ok else 1
    return 0


def avance(a: argparse.Namespace) -> int:
    acumulado = sum(a.actas)
    porcentaje = round(acumulado / a.total * 100, 2)
    saldo = a.total - acumulado
    print(f"Actas: {' + '.join(pesos(v) for v in a.actas)} = {pesos(acumulado)}")
    print(f"Porcentaje de ejecución: {pesos(acumulado)} / {pesos(a.total)} = {porcentaje:.2f} %")
    print(f"Saldo por pagar: {pesos(saldo)}")
    fallas = 0
    if a.porcentaje_declarado is not None and abs(a.porcentaje_declarado - porcentaje) > 0.01:
        print(f"  ✗ el informe declara {a.porcentaje_declarado} %")
        fallas += 1
    if a.saldo_declarado is not None and a.saldo_declarado != saldo:
        print(f"  ✗ el informe declara saldo {pesos(a.saldo_declarado)}")
        fallas += 1
    return 1 if fallas else 0


def seguridad_social(a: argparse.Namespace) -> int:
    ibc = max(a.valor_mensual * 0.40, a.smmlv)
    pension, salud, arl = ibc * 0.16, ibc * 0.125, ibc * ARL[a.riesgo] / 100
    total = pension + salud + arl
    origen = "40 % del valor mensual" if a.valor_mensual * 0.40 >= a.smmlv else "piso de 1 SMMLV (el 40 % queda por debajo)"
    print(f"IBC {pesos(ibc)} ({origen})")
    print(f"Pensión 16 % {pesos(pension)} · Salud 12,5 % {pesos(salud)} · ARL {a.riesgo} ({ARL[a.riesgo]} %) {pesos(arl)}")
    print(f"Total esperado {pesos(total)} (la PILA redondea a la centena: diferencias de cientos de pesos son normales)")
    if a.pagado is not None:
        diferencia = a.pagado - total
        print(f"Pagado en la planilla {pesos(a.pagado)} → diferencia {pesos(diferencia)}")
        if diferencia < -1000:
            print("  ✗ pagó de menos: revisar IBC o nivel de riesgo")
            return 1
    return 0


def sumar_meses(fecha_base: dt.date, meses: int) -> dt.date:
    mes = fecha_base.month - 1 + meses
    anio, mes = fecha_base.year + mes // 12, mes % 12 + 1
    dia = min(fecha_base.day, calendar.monthrange(anio, mes)[1])
    return dt.date(anio, mes, dia)


def dias_comerciales(desde: dt.date, hasta: dt.date) -> int:
    """Días entre dos fechas, ambas incluidas, con la convención comercial de meses de 30 días."""
    d1, d2 = min(desde.day, 30), min(hasta.day, 30)
    return (hasta.year - desde.year) * 360 + (hasta.month - desde.month) * 30 + (d2 - d1) + 1


def periodos(a: argparse.Namespace) -> int:
    inicio, fin = dt.date.fromisoformat(a.inicio), dt.date.fromisoformat(a.fin)
    k, acumulado = 1, 0
    while True:
        desde = sumar_meses(inicio, k - 1)
        hasta = sumar_meses(inicio, k) - dt.timedelta(days=1)
        if desde > fin:
            break
        if hasta >= fin:
            completo = hasta == fin
            dias = 30 if completo else dias_comerciales(desde, fin)
            if a.total is not None:
                valor = a.total - acumulado  # el último acta cierra el contrato al peso
            else:
                valor = a.mensual if completo else a.mensual * dias // 30
            acumulado += valor
            print(f"Informe {k}: {desde} → {fin} ({'mes completo' if completo else f'{dias} días comerciales'})"
                  f" · {pesos(valor)} · final")
            break
        acumulado += a.mensual
        print(f"Informe {k}: {desde} → {hasta} · {pesos(a.mensual)}")
        k += 1
    print(f"Suma de las actas: {pesos(acumulado)}")
    if a.total is None:
        print("Ojo: sin --total el último valor es una estimación; el que manda es el del contrato (total − actas previas).")
    elif acumulado != a.total:
        print(f"  ✗ la suma no da el valor total {pesos(a.total)}")
        return 1
    return 0


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="comando", required=True)
    p = sub.add_parser("fecha")
    p.add_argument("--fin-periodo", required=True)
    p.add_argument("--pago-ss", required=True)
    p.add_argument("--firma")
    p = sub.add_parser("avance")
    p.add_argument("--total", type=int, required=True)
    p.add_argument("--actas", type=int, nargs="+", required=True)
    p.add_argument("--porcentaje-declarado", type=float)
    p.add_argument("--saldo-declarado", type=int)
    p = sub.add_parser("ss")
    p.add_argument("--valor-mensual", type=int, required=True)
    p.add_argument("--riesgo", choices=list(ARL), required=True)
    p.add_argument("--smmlv", type=int, default=SMMLV_2026)
    p.add_argument("--pagado", type=int)
    p = sub.add_parser("periodos")
    p.add_argument("--inicio", required=True)
    p.add_argument("--fin", required=True)
    p.add_argument("--mensual", type=int, required=True)
    p.add_argument("--total", type=int, help="Valor total del contrato (con adición si la hay)")
    a = parser.parse_args()
    return {"fecha": fecha, "avance": avance, "ss": seguridad_social, "periodos": periodos}[a.comando](a)


if __name__ == "__main__":
    sys.exit(main())
