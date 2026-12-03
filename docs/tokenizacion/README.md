# Documentos de tokenización

Tres documentos vivos de realto, con la identidad de la marca (canon §1–3):

| Archivo | Qué es | Para quién |
| --- | --- | --- |
| `informe-tokenizacion-realto.pdf` | Informe completo: qué es la tokenización, mercados, redes, Argentina, casos globales y locales, escenarios, preguntas de la gente, verificación. | Respaldo y referencia: socios, inversores, asesores. |
| `estrategia-venta-inmuebles-tokenizados.pdf` | Estrategia de venta basada en la confianza verificable: oferta pública o privada, canales, públicos, competencia, mensaje, reglas de publicidad y plan. | El equipo de realto. Documento de trabajo interno. |
| `roadmap-tokenizacion-inmuebles.pdf` | Road map para tokenizar un inmueble en Argentina, fase por fase, con casos reales como ejemplo. | El dueño de un activo y el equipo de realto. |

Los `.html` de esta carpeta son la versión lista para imprimir de cada PDF.

## Reglas

- **Todo dato se verifica antes de entrar, y la verificación se registra en `VERIFICACION.md`.** Una fuente primaria (emisor, regulador, Boletín Oficial, RWA.xyz) o dos medios serios que coincidan. Lo que no se confirma se marca como no confirmado o se deja afuera.
- **Cada cifra lleva su fuente y su fecha.** Las fuentes van como enlace en el HTML de origen; el build las convierte en notas numeradas al final de cada capítulo.
- **Nada clickeable en el PDF.** Sin enlaces, sin campos de formulario.
- **Voz del canon (§4).** Nada de promesas de rendimiento. Los estados regulatorios se afirman solo si están confirmados.
- **Revalidar las cifras de mercado cada ~90 días.** Y cada vez que se trabaje sobre realto y aparezca data nueva.

## Cómo actualizar

0. **Fecha de corte.** Si se actualizan datos, cambiar `CORTE` en `src/build.py`: es la única fecha visible de los documentos y se refleja en los dos.
1. Editar el contenido en `src/informe.body.html` o `src/roadmap.body.html`. Los estilos compartidos están en `src/base.css`, los de los diagramas del road map en `src/diagrams.css`, y los gráficos con datos en `src/charts.js`, cuyos datos están escritos en el propio archivo.
2. Generar los HTML desde la raíz del repo:

   ```
   python3 docs/tokenizacion/src/build.py
   ```

3. Exportar a PDF:
   - **Con Claude Code:** pedile que los exporte con Playwright (`page.pdf` en A4, con `printBackground: true` y media `print`).
   - **A mano:** abrir cada `.html` con Live Server en Chrome y elegir Imprimir → Guardar como PDF. Tamaño A4, márgenes predeterminados y "Gráficos de fondo" activado.
4. **Números de página del índice.** Con los PDF recién exportados, correr
   `python3 docs/tokenizacion/src/paginate.py` (requiere `pypdf`: `pip install pypdf`).
   Eso anota en `src/pages.json` dónde empieza cada capítulo. Después hay que
   volver a correr `build.py` y exportar los PDF otra vez. Si un cambio mueve
   páginas, se repite el ciclo hasta que `pages.json` no cambie.
5. Actualizar la fecha de corte en la portada y, si cambió algún dato del informe de julio 2026, sumarlo a la parte "Verificación y cierre".

`src/build.py` es un script local para generar documentos. No es parte del sitio, que sigue sin build (canon §5).

## Pendientes

Ver la sección "Pendiente" de la última auditoría en `VERIFICACION.md`.
