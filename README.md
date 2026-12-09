# Generador de Archivos

Genera la documentación de un cambio urgente Oracle a partir de un formulario. Tiene un selector de **tipo de caso**:

| Caso | Para qué sirve |
|---|---|
| Transferir datos de viaje SMA | Pasar evidencias fotográficas y peso bruto de un viaje a otro |
| Asignar proformas a MTC (TPS CECO) | Asignar proformas faltantes a los certificados de un Packing List |

## Para usarlo (equipo)
1. Descarga `dist/generador_archivos.html` y ábrelo con doble clic en Chrome, Edge o Firefox. No requiere internet ni instalación.
2. Elige el caso, tu perfil y llena los datos.
3. **Paso 1: "Generar Wiki + Source Procedure"** → ZIP con `WIKI_{ticket}.md`, `M2K_I_{ticket}_SP.md` y la carpeta `.attachments` si adjuntaste imágenes.
4. Con el SP, genera el M2K en Oasis y captúralo en el campo **M2K Oasis**.
5. **Paso 2: "Generar Release Plan + Test Evidence"** → ZIP con `RP - {solman}.docx` y `TE - {solman}.docx`.

### Caso "Asignar proformas"
- Carga el CSV exportado de TPS CECO (columnas Certificado, Packing List, Remisión, CV / Partida; si trae No. Proforma, también la usa).
- La tabla se puede editar, agregar o quitar filas. Captura la proforma de cada fila.
- De esa tabla salen: los UPDATE del SP (uno por fila), las tablas de la wiki y la lista de proformas del Resultado.
- Puedes adjuntar una captura por remisión; aparece bajo su remisión en la wiki.
- Si el CSV está en Excel, guárdalo como CSV (UTF-8).

## Estructura
```
dist/            generador_archivos.html (lo que se reparte; se genera con build.py)
plantillas/
  viaje/         RP.docx, TE.docx, SOURCE_PROCEDURE.txt, WIKI.md
  proformas/     RP.docx, TE.docx, SOURCE_PROCEDURE.txt, WIKI.md
prompts/         respaldo_sql_csv.md, respaldo_evidencia_fotografica.md
config/          perfiles.json (nombre y correo de cada persona)
src/             index.template.html (formulario y lógica)
vendor/          jszip.min.js (incluida para trabajar sin internet)
build.py         une todo y genera dist/
```

## Para mantenerlo
Después de cualquier cambio: `python build.py` y sube también `dist/generador_archivos.html`.

| Quiero... | Edito |
|---|---|
| Agregar o quitar una persona | `config/perfiles.json` |
| Cambiar los prompts de respaldo | `prompts/` |
| Cambiar el SP o la wiki de un caso | `plantillas/<caso>/SOURCE_PROCEDURE.txt` / `WIKI.md` |
| Cambiar el Release Plan o Test Evidence | `plantillas/<caso>/RP.docx` / `TE.docx` (ver aviso) |
| Cambiar bases, esquemas o sistema de un caso | objeto `CASES` en `src/index.template.html` |
| Agregar campos o cambiar el formulario | `src/index.template.html` |

### Marcadores de las plantillas de texto
- **viaje:** `[numero de ticket]`, `[TITULO]`, `[SOLMAN]`, `[SAP ID]`, `[VIAJE ORIGEN]`, `[VIAJE NUEVO]`, `[NUMERO TICKET]`, `[NUMERO SOLMAN]`, `[NOMBRE DEL USUARIO AFECTADO]`, `AQUI SE PONE LO DEL ARCHIVO SOURCE PROCEDURE`.
- **proformas, SP:** `[NUMERO DE TICKET]`, `[NUMERO TICKET]`, `[TICKET]`, `[TITULO]`, `[SOLMAN]`, `[NUMERO DE USUARIO]` (SAP ID) y el bloque de UPDATE entre `[ESTA PARTE DE LOS UPDATE...]` y `[ESTE ES EL CONTADOR]`, que se repite por cada fila. Dentro del bloque: `[NUMERO PROFORMA]`, `[PACKING LIST]`, `[CV SIN EL / PARTIDA...]`, `[MTC NUMERO DE CERTIFICADO]`, `[NUMERO DE REMISION]`.
- **proformas, wiki:** `[NUMERO TICKET]`, `[NUMERO SOLMAN]`, `[TITULO]`, `[NOMBRE DEL USUARIO AFECTADO]`, `[OBJETIVO]`, `[VIAJE]`, `[PACKING LIST]`, `[PACKING LIST SQL]`, `[TEXTO DEL USUARIO]`, `[TABLA SOLICITUD]`, `[IMAGEN TICKET]`, `[IMAGEN CONSULTA]`, `[TABLA VALIDACION]`, `[BLOQUES REMISION]`, `[TABLA PROFORMAS]`, `[SOURCE PROCEDURE]`.

### RP y TE (Word)
Las plantillas llevan los valores de ejemplo de un ticket real y el programa busca esos textos exactos para cambiarlos (la lista está en `docMap` de cada caso en `src/index.template.html`). Valores de ejemplo: viaje (`8000170620`, `9125322`, `306025`, `307279`, `M2K_0000001711_SP`, `BD_ORIGEN`, `BD_DESTINO`...) y proformas (`8000170494`, `9120029`, `M2K_0000006176_SP`, `TAMTR03Q`, `TAMTR05P`, `23/11/2026`...).

> **Aviso:** si reemplazas un .docx, conserva esos valores de ejemplo o actualiza `docMap`. Word a veces parte un texto en fragmentos internos y deja de encontrarse. Después de cambiar una plantilla, genera un ZIP de prueba y revisa los .docx.

### Agregar un caso nuevo
1. Crea `plantillas/<caso>/` con `RP.docx`, `TE.docx`, `SOURCE_PROCEDURE.txt` y `WIKI.md`.
2. Agrega el nombre del caso a `CASOS` en `build.py`.
3. En `src/index.template.html`: agrega una opción en el selector `#caso` y un objeto en `CASES` (bases, textos automáticos, campos obligatorios, SP, wiki y `docMap`). Puedes copiar el de `viaje`.

## Pendientes
- Prompt definitivo de respaldo SQL/CSV (hoy es provisional).
