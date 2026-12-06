# Documento curricular base

Este repositorio mantiene el documento curricular actualizado de la carrera de Ingeniería Electromecánica. Se creó a partir del contenido de las páginas 25 a 80 del documento original de creación de la carrera, conservado en `EIEM-TEC/CLIE`.

El documento original de `CLIE` ya fue aprobado y no debe modificarse. Es la referencia histórica de la creación de la carrera. Este documento de `base` permite reflejar la evolución posterior del programa sin alterar esa referencia ni atribuir a las modificaciones posteriores la aprobación del original.

## Responsabilidad de cada repositorio

- `CLIE`: conserva el documento original aprobado y sus antecedentes históricos. No se utiliza para realizar modificaciones curriculares futuras.
- `cursos`: es la fuente de verdad de los datos curriculares vigentes, los programas de curso y su generación. Allí se mantienen los insumos y se generan programas, mallas, gráficos y tablas.
- `base`: reúne el documento curricular vivo que debe reflejar los cambios en los programas de curso y en la estructura curricular general, según las secciones y recursos que resulten afectados.

## Cómo mantener actualizado el documento

Cada modificación de un programa de curso o de la estructura curricular debe revisarse también por su impacto en este documento: plan de estudios, requisitos y correquisitos, créditos, saberes, rasgos del perfil, ejes, mallas, gráficos y demás contenido relacionado.

1. Actualice los datos correspondientes en `cursos`, que es su fuente de verdad, y regenere las salidas afectadas.
2. Actualice en `base` el texto, las tablas y los recursos afectados para mantenerlos coherentes con esos datos. No mantenga CSV curriculares duplicados en este repositorio.
3. Compile y revise el documento, y describa en el historial de cambios qué se modificó y por qué. Distinga las propuestas pendientes de los cambios aprobados cuando corresponda; una edición del repositorio no constituye una aprobación institucional.

Actualmente se descargan automáticamente las mallas y los gráficos publicados en `cursos`. Esto no sincroniza por sí solo el texto ni las tablas de `contenido.tex`: esas partes requieren actualización explícita cuando cambie la información que representan. Si una actualización relacionada queda pendiente en el otro repositorio, debe indicarse al entregar el cambio.

## Edición y compilación

1. Abra la carpeta `base` como carpeta de trabajo en VS Code.
2. Instale las extensiones LaTeX Workshop y un ejecutable de Tectonic si todavía no están disponibles.
3. Edite `main.tex` para el formato general y `contenido.tex` para el contenido curricular vigente. La configuración incluida compila al guardar y abre el PDF en una pestaña.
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

## Importación histórica desde el DOCX

`generar_desde_docx.py` se conserva como herramienta de la importación inicial. No es el flujo de mantenimiento del documento vigente: vuelve a crear `contenido.tex` y podría sobrescribir modificaciones posteriores. No se debe modificar el documento aprobado de `CLIE` para alimentar este script ni ejecutarlo como paso rutinario de actualización.

## Gráficos curriculares

La fuente de verdad y el código de generación están en el repositorio `cursos`.
El comando `python scripts/gen_graficos.py`, ejecutado desde ese repositorio,
lee `inputs/saberes/saberes.csv` y `outputs/mallas/areas.csv`, y publica los PDF
en `outputs/graficos`. Este repositorio solo conserva las copias necesarias para
compilar el documento.
