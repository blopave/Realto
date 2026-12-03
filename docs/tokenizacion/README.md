# Documentos de tokenización

**El documento principal es el informe `informe-tokenizacion-realto.pdf`** («Tokenización, de punta a punta»): el mundo, Argentina, cómo se tokeniza un activo en ocho pasos, cómo se vende y qué significa para realto, con glosario, anexos y fuentes. Es la base de formación de quien se suma al equipo y respaldo para socios y asesores. Su fuente es `src/informe.body.html`, y `informe-tokenizacion-realto.html` es la versión lista para imprimir.

**Para cualquiera: `tokenizacion-en-breve-realto.pdf`** («Cómo se tokeniza un activo», 4 páginas): el proceso de punta a punta, desde que llega el dueño del activo hasta que las fichas se venden y se revenden, sin tecnicismos. Fuente: `src/breve.body.html`. Todo su contenido sale del informe (capítulos 13 a 22); si cambia el informe, se revisa también el breve.

El informe, el road map y la estrategia de venta anteriores se borraron el 03/12/2026: su contenido vive en el informe (y en el historial de git).

## Reglas

- **Todo dato se verifica antes de entrar, y la verificación se registra en `VERIFICACION.md`.** Una fuente primaria (emisor, regulador, Boletín Oficial, RWA.xyz) o dos medios serios que coincidan. Lo que no se confirma se marca como no confirmado o se deja afuera.
- **Cada cifra lleva su fuente y su fecha.** Las fuentes van como enlace en el HTML de origen; el build las convierte en notas numeradas al final de cada capítulo.
- **Nada clickeable en el PDF.** Sin enlaces, sin campos de formulario.
- **Voz del canon (§4).** Nada de promesas de rendimiento. Los estados regulatorios se afirman solo si están confirmados.
- **Revalidar las cifras de mercado cada ~90 días.** Y cada vez que se trabaje sobre realto y aparezca data nueva.

## Cómo actualizar

0. **Fecha de corte.** Si se actualizan datos, cambiar `CORTE` en `src/build.py`: es la única fecha visible de los documentos y se refleja en todo el documento.
1. Editar el contenido en `src/informe.body.html`. Los estilos están en `src/base.css`, la edición papel en `src/paper.css`, los diagramas en `src/diagrams.css`, y los gráficos con datos en `src/charts.js`, cuyos datos están escritos en el propio archivo.
2. Generar los HTML desde la raíz del repo:

   ```
   python3 docs/tokenizacion/src/build.py
   ```

3. Exportar a PDF:
   - **Con Claude Code:** pedile que los exporte con Playwright (`page.pdf` en A4, con `printBackground: true`, `preferCSSPageSize: true` y media `print`), lanzando el Chrome instalado (`channel: 'chrome'`): así salen el encabezado corrido y el número de página.
   - **A mano:** abrir cada `.html` con Live Server en Chrome y elegir Imprimir → Guardar como PDF. Tamaño A4, márgenes predeterminados y "Gráficos de fondo" activado.
4. **Números de página del índice.** Con los PDF recién exportados, correr
   `python3 docs/tokenizacion/src/paginate.py` (requiere `pypdf`: `pip install pypdf`).
   Eso anota en `src/pages.json` dónde empieza cada capítulo. Después hay que
   volver a correr `build.py` y exportar los PDF otra vez. Si un cambio mueve
   páginas, se repite el ciclo hasta que `pages.json` no cambie.
5. Actualizar la fecha de corte en la portada y registrar en `VERIFICACION.md` cualquier dato nuevo o corregido.

`src/build.py` es un script local para generar documentos. No es parte del sitio, que sigue sin build (canon §5).

## Pendientes

Ver la sección "Pendiente" de la última auditoría en `VERIFICACION.md`.

## Notas de armado

- El informe junta sus fuentes en el anexo G (modo `end` en `build.py`), agrupadas por capítulo.
- **Páginas casi vacías:** después de exportar y paginar, `python3 src/viudas.py` marca en `src/tight.json` las secciones cuya última página queda con pocas líneas; `build.py` las aprieta (tres niveles). Repetir build → exportar → paginar → viudas hasta que no haya cambios.
- **El informe y el breve van en edición papel** (`src/paper.css`, se activa con el tema `paper` en `build.py`): fondo blanco, texto en Source Serif 4 y títulos en Source Sans 3, títulos en azul tinta, ámbar como acento, figuras numeradas por capítulo (Figura 7.2) y tablas con filetes. Los documentos de archivo siguen en navy.
- Para que el fondo navy cubra la página entera en el PDF, la impresión usa `color-scheme: light` (Chrome no pinta el fondo de `@page` en modo oscuro).
