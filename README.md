# Generador de Archivos

Genera la documentación de un cambio urgente Oracle (Release Plan, Test Evidence, Source Procedure y Wiki) a partir de un formulario.

## Para usarlo (equipo)
1. Descarga `dist/generador_archivos.html`.
2. Ábrelo con doble clic en Chrome, Edge o Firefox. No requiere internet ni instalación.
3. Llena el formulario y pulsa **Generar y descargar ZIP**.

El ZIP trae `RP - {solman}.docx`, `TE - {solman}.docx`, `M2K_I_{ticket}_SP.md`, `WIKI_{ticket}.md` y la carpeta `.attachments` si adjuntaste imágenes.

## Para mantenerlo
```
dist/       HTML final que se reparte (se genera con build.py)
plantillas/ RP.docx, TE.docx, SOURCE_PROCEDURE.txt, WIKI.md
prompts/    respaldo_sql_csv.md, respaldo_evidencia_fotografica.md
config/     perfiles.json (nombre y correo de cada persona)
src/        index.template.html (formulario y lógica)
vendor/     jszip.min.js (librería ZIP, incluida para trabajar sin internet)
build.py    une todo y genera dist/
```

Después de cualquier cambio: `python build.py` y sube también `dist/generador_archivos.html`.

### Qué editar según lo que quieras cambiar
| Quiero... | Edito |
|---|---|
| Agregar o quitar una persona | `config/perfiles.json` |
| Cambiar el prompt de respaldo SQL/CSV | `prompts/respaldo_sql_csv.md` |
| Cambiar el prompt de evidencia fotográfica | `prompts/respaldo_evidencia_fotografica.md` |
| Cambiar el SP o la wiki | `plantillas/SOURCE_PROCEDURE.txt` / `plantillas/WIKI.md` |
| Cambiar el Release Plan o Test Evidence | `plantillas/RP.docx` / `plantillas/TE.docx` (ver aviso) |
| Agregar campos o cambiar el formulario | `src/index.template.html` |

### Cómo se sustituyen los datos
- **SP y Wiki (texto):** se reemplazan marcadores entre corchetes: `[numero de ticket]`, `[TITULO]`, `[SOLMAN]`, `[SAP ID]`, `[VIAJE ORIGEN]`, `[VIAJE NUEVO]`, `[NUMERO TICKET]`, `[NUMERO SOLMAN]`, `[NOMBRE DEL USUARIO AFECTADO]`. En la wiki, `AQUI SE PONE LO DEL ARCHIVO SOURCE PROCEDURE` se cambia por el SP.
- **RP y TE (Word):** las plantillas llevan los valores de ejemplo del ticket 9125322 (`8000170620`, `9125322`, `Leonardo Azamar`, `25/11/2026`, `306025`, `307279`, `M2K_0000001711_SP`, `lazamar@tenaris.com`, `BD_ORIGEN`, `BD_DESTINO`, `TAM-SICRAM`, etc.) y el programa busca esos textos exactos para cambiarlos.

> **Aviso:** si reemplazas `RP.docx` o `TE.docx`, conserva esos valores de ejemplo tal cual. Si usas otros, actualiza la tabla de reemplazos en la función `buildDocx` de `src/index.template.html`.
> Al editar en Word, un texto puede quedar partido en varios fragmentos internos y dejar de reemplazarse. Después de cambiar una plantilla, genera un ZIP de prueba y revisa los .docx.

## Nombres de las bases de datos
El repo no contiene los nombres reales de las bases. La plantilla `RP.docx` usa `BD_ORIGEN` y `BD_DESTINO`, y en el formulario cada persona escribe el nombre de su base una sola vez: el navegador lo recuerda en esa computadora (también SAP ID, perfil y tema claro/oscuro). Esos datos no salen de la máquina ni se suben al repo.

## Pendientes
- Prompt definitivo de respaldo SQL/CSV (hoy es provisional).
- Plantillas para otros sistemas (se pueden agregar nuevas carpetas dentro de `plantillas/`).
