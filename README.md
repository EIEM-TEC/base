# Documento curricular base

Este proyecto contiene en LaTeX el contenido comprendido entre las páginas 25 y 80 de `../00_documento_final.pdf`. El texto, las tablas y las figuras se recuperan desde la versión más reciente de `../documento_final.docx`.

## Edición y compilación

1. Abra la carpeta `base` como carpeta de trabajo en VS Code.
2. Instale las extensiones LaTeX Workshop y un ejecutable de Tectonic si todavía no están disponibles.
3. Edite `main.tex` para el formato general y `contenido.tex` para el contenido transcrito. La configuración incluida compila al guardar y abre el PDF en una pestaña.
4. También puede compilar desde la terminal con:

   ```powershell
   tectonic --synctex --keep-logs main.tex
   ```

El resultado esperado es `main.pdf`.

## Recursos curriculares

Antes de cada compilación iniciada por LaTeX Workshop, `actualizar_recursos.py`
sincroniza desde `EIEM-TEC/cursos` las cuatro mallas y los seis gráficos usados
en el documento. Los PDF quedan en `mallas/` y `graficos/` y se incluyen
directamente desde LaTeX. Si no hay conexión, la compilación usa las últimas
copias descargadas.

Para actualizarlas manualmente, ejecute:

```powershell
python actualizar_recursos.py
```

## Regenerar desde el DOCX

Si cambia el documento maestro, ejecute `generar_desde_docx.py` con el Python incluido en el entorno de trabajo. El script vuelve a crear `contenido.tex` y extrae las figuras correspondientes.

## Gráficos curriculares

La fuente de verdad y el código de generación están en el repositorio `cursos`.
El comando `python scripts/gen_graficos.py`, ejecutado desde ese repositorio,
lee `inputs/saberes/saberes.csv` y `outputs/mallas/areas.csv`, y publica los PDF
en `outputs/graficos`. Este repositorio solo conserva las copias necesarias para
compilar el documento.
