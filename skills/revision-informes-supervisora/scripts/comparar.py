"""Compara dos versiones de un documento (.docx, .xlsx o .pdf) y muestra qué cambió en el texto.

Uso:
    python comparar.py ORIGINAL MODIFICADO

Sirve al auditor para confirmar que una firma o un ajuste no rompió nada: lista las líneas que cambiaron,
el número de imágenes de cada versión y, en PDF, el número de páginas. Código de salida 0 si el texto es
idéntico, 1 si hay diferencias (que el auditor debe explicar una por una).
"""
from __future__ import annotations

import difflib
import sys
import tempfile
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import extraer  # noqa: E402


def texto_de(ruta: Path) -> tuple[str, str]:
    ext = ruta.suffix.lower()
    if ext == ".docx":
        texto, _, _ = extraer.extraer_docx(ruta)
        with zipfile.ZipFile(ruta) as z:
            imagenes = len([n for n in z.namelist() if n.startswith("word/media/")])
        return texto, f"imágenes: {imagenes}"
    if ext == ".xlsx":
        texto, _, _ = extraer.extraer_xlsx(ruta)
        with zipfile.ZipFile(ruta) as z:
            imagenes = len([n for n in z.namelist() if n.startswith("xl/media/")])
        return texto, f"imágenes: {imagenes}"
    if ext == ".pdf":
        texto, paginas, _ = extraer.extraer_pdf(ruta)
        return texto, f"páginas: {paginas}"
    raise SystemExit(f"Formato no soportado: {ext}")


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    original, modificado = Path(sys.argv[1]), Path(sys.argv[2])
    texto_a, resumen_a = texto_de(original)
    texto_b, resumen_b = texto_de(modificado)
    print(f"ORIGINAL   {original.name} · {resumen_a}")
    print(f"MODIFICADO {modificado.name} · {resumen_b}")
    diferencias = [l for l in difflib.unified_diff(texto_a.splitlines(), texto_b.splitlines(), "original",
                                                     "modificado", lineterm="", n=0)
                   if not l.startswith(("---", "+++", "@@")) and "(imágenes en el documento" not in l]
    if not diferencias:
        print("TEXTO IDÉNTICO")
        return 0
    print(f"{len(diferencias)} líneas distintas:")
    for linea in diferencias[:200]:
        print("  " + linea[:300])
    return 1


if __name__ == "__main__":
    sys.exit(main())
