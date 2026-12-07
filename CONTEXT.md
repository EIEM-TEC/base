# Base - living curriculum document

One job: reconcile the living document with current authoritative curriculum data.

## Inputs
- Reference for recovered presentation decisions: [CHAT_CONTEXT.md](CHAT_CONTEXT.md).
- Working: `contenido.tex`, `main.tex`, and existing local diffs.
- Reference: `AGENTS.md`, `README.md`, `actualizar_recursos.py`, and
  `.vscode/settings.json` for the actual build/download behavior.
- Working: affected verified resources in `mallas/` and `graficos/`.

Obtain affected definitions from `EIEM-TEC/cursos`; use its current source
revision. Do not use the historical import as a maintenance workflow.

## Process
1. Preserve existing edits and locate affected text, tables, and figures.
2. Choose the resource mode: published download, existing cache, or verified
   local outputs from the sibling curriculum checkout. Record the chosen source.
3. Update the applicable document sections explicitly; copied graphics do not
   synchronize text or tables.
4. For published resources, run `python actualizar_recursos.py` from this root.
   Record warnings: its fallback can retain older local PDFs.
5. Compile from this repository root with `tectonic -X compile main.tex`.
   This direct command does not download PDFs. VS Code's recipe downloads
   first; do not use it over deliberately selected local resources.
6. Do not run `generar_desde_docx.py` routinely; it can overwrite live content.

## Outputs
- Updated document sources, affected local resource copies, and `main.pdf`.
- Validation/provenance and remaining curriculum handoffs in the task record.

## Check
A reviewer opens the affected rendered pages and compares their text, tables,
and figures with the selected current curriculum inputs. Record source mode,
rendered checks, and unresolved handoffs; keep proposal and approval distinct.
