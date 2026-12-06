# Contexto del documento curricular

Este repositorio mantiene el documento curricular vivo de Ingeniería Electromecánica. Su contenido inicial provino del documento de creación de la carrera conservado en `EIEM-TEC/CLIE`.

## Referencia histórica y fuentes vigentes

- El documento original de `CLIE` ya fue aprobado y no debe modificarse. No traslade a ese repositorio las modificaciones curriculares posteriores.
- `EIEM-TEC/cursos` es la fuente de verdad de los datos curriculares y programas de curso vigentes. Sus insumos están en `inputs`, sus procesos en `scripts` y sus productos en `outputs`.
- `base` debe reflejar la evolución de los programas de curso y de la estructura curricular general en el documento, las tablas y los recursos afectados.
- No restaure datos históricos de `CLIE` sobre datos vigentes de `cursos` ni cree CSV curriculares duplicados en `base`.

## Al realizar modificaciones

1. Revise los insumos actuales de `cursos` y los cambios locales del usuario antes de editar información curricular.
2. Actualice los datos en su fuente de verdad y regenere los productos afectados dentro del alcance solicitado. Mantenga coherentes las partes relacionadas de `base`.
3. La descarga de mallas y gráficos desde GitHub no actualiza automáticamente el texto ni las tablas de `contenido.tex`. Revise y actualice esas partes explícitamente cuando corresponda.
4. No ejecute `generar_desde_docx.py` como paso rutinario: es una herramienta de importación histórica que puede sobrescribir cambios posteriores.
5. Compile y revise el documento cuando cambie su contenido o presentación. Describa el cambio y cualquier actualización relacionada que quede pendiente en otro repositorio.
6. No presente una modificación como institucionalmente aprobada sin respaldo. Conserve la distinción entre el original aprobado, las propuestas y los cambios posteriores aprobados.

Consulte `README.md` para el flujo de actualización y compilación.

Contrato operativo y selección de recursos: [CONTEXT.md](CONTEXT.md).
