import re

def solo_decimales(entrada):
    return re.fullmatch(r"([0-9]+(\.[0-9]*)?)?", entrada) is not None

def solo_numeros(entrada):
    return entrada == "" or (entrada.isdigit() and entrada.isascii())

def titulo(t, txt):
    t.append(f"\n{txt}\n" + "-" * len(txt))


def plano(t, d, sufijo=""):
    for k, v in d.items():
        t.append(f"  {k}: {v}{sufijo}")


def anidado(t, d):
    for k, sub in d.items():
        t.append(f"  {k}")
        for k2, v in sub.items():
            t.append(f"      {k2}: {v}")


def formatear_resultado(r):
    t = []

    titulo(t, "RESUMEN")
    t.append(f"  Estado: {r['estado_solucion']}")
    t.append(f"  Cobertura global: {r['cobertura_global_pct']}%")
    t.append(f"  Demanda no atendida: {r['demanda_no_atendida_total']}")
    t.append(f"  Costo total de transporte: {r['costo_total_transporte']}")

    titulo(t, "COBERTURA POR ZONA")
    plano(t, r["cobertura_por_zona_pct"], "%")

    titulo(t, "COBERTURA POR TIPO DE AYUDA")
    plano(t, r["cobertura_por_ayuda_pct"], "%")

    titulo(t, "RUTAS UTILIZADAS")
    for ru in r["rutas_utilizadas"]:
        t.append(f"  {ru['centro']} → {ru['zona']}: "
                 f"{ru['total_unidades']} u, costo {ru['costo_ruta']}")
        for a, q in ru["detalle"].items():
            t.append(f"      {a}: {q}")

    titulo(t, "RECIBIDO POR ZONA")
    anidado(t, r["recibido_por_zona"])

    titulo(t, "INVENTARIO RESTANTE")
    anidado(t, r["inventario_restante"])

    return "\n".join(t)