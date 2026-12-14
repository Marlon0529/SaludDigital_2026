"""
main.py – Orquestador del flujo Big Data de SaludDigital_2026.

Ejecuta, en orden, los notebooks de la carpeta /scripts y guarda sus resultados:
  1. Crear carpetas      2. Crear estructura    3. Generar datos
  4. Proceso ETL         5. Carga en MongoDB    6. Reportes

Uso:
    python main.py            # ejecuta todo el flujo
    python main.py 4 6        # ejecuta solo los notebooks 4 a 6
"""
import sys
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient

BASE = Path(__file__).resolve().parent
SCRIPTS = BASE / "scripts"


def ejecutar(nb_path: Path) -> None:
    nb = nbformat.read(nb_path, as_version=4)
    NotebookClient(nb, timeout=900, kernel_name="python3",
                   resources={"metadata": {"path": str(SCRIPTS)}}).execute()
    nbformat.write(nb, nb_path)


def main() -> int:
    notebooks = sorted(SCRIPTS.glob("[0-9]_*.ipynb"))
    desde, hasta = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) == 3 else (1, 99)
    notebooks = [n for n in notebooks if desde <= int(n.name.split("_")[0]) <= hasta]

    print("=" * 60)
    print(" SaludDigital_2026 – Flujo Big Data de pacientes")
    print("=" * 60)
    for nb in notebooks:
        inicio = time.time()
        print(f"▶ {nb.name:<35}", end="", flush=True)
        try:
            ejecutar(nb)
        except Exception as e:  # noqa: BLE001
            print(f"✖ ERROR\n{e}")
            return 1
        print(f"✔ {time.time() - inicio:5.1f} s")
    print("Flujo completado. Revise /database y /reports.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
