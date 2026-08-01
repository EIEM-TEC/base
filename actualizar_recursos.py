"""Sincroniza los PDF publicados por EIEM-TEC/cursos que usa el documento.

Las mallas y los gráficos curriculares se descargan desde la rama ``master``.
Si GitHub no está disponible, se conservan las últimas copias locales.
"""

from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parent
BASE_URL = "https://raw.githubusercontent.com/EIEM-TEC/cursos/master/outputs"
RECURSOS = {
    "mallas": ("mallaTRC.pdf", "mallaINS.pdf", "mallaAER.pdf", "mallaCIB.pdf"),
    "graficos": ("TRC.pdf", "porcTRC.pdf", "INS.pdf", "AER.pdf", "SCF.pdf", "ENF.pdf"),
}


def descargar(carpeta: str, nombre: str) -> None:
    directorio = ROOT / carpeta
    directorio.mkdir(parents=True, exist_ok=True)
    destino = directorio / nombre
    solicitud = Request(
        f"{BASE_URL}/{carpeta}/{nombre}",
        headers={"User-Agent": "documento-curricular-base"},
    )
    try:
        with urlopen(solicitud, timeout=30) as respuesta:
            contenido = respuesta.read()
    except (OSError, URLError) as error:
        if destino.is_file():
            print(f"Aviso: no se pudo actualizar {carpeta}/{nombre}; se usa la copia local.")
            return
        raise SystemExit(f"No se pudo descargar {carpeta}/{nombre}: {error}") from error

    if not contenido.startswith(b"%PDF-"):
        raise SystemExit(f"La descarga de {carpeta}/{nombre} no es un PDF válido.")

    temporal = destino.with_suffix(".pdf.tmp")
    temporal.write_bytes(contenido)
    temporal.replace(destino)
    print(f"Actualizado: {destino.relative_to(ROOT)}")


def main() -> None:
    for carpeta, nombres in RECURSOS.items():
        for nombre in nombres:
            descargar(carpeta, nombre)


if __name__ == "__main__":
    main()
