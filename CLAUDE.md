# realto — Canon del proyecto

Este documento es el canon permanente del repo. Toda sesión (Claude o humana) lo
lee al empezar y lo respeta. Ningún cambio de identidad, tipografía, voz o
paleta se hace sin decisión explícita del dueño del proyecto.

Si algo choca con este documento, el canon gana. Si el canon está mal, se
actualiza acá primero y después se toca el código.

---

## 1. Marca

**Decisión del dueño (03/12/2026): el proyecto se llama realto** (antes lucid,
que quedó borrado del repo; LUCID estaba tomada en INPI cl. 36). Ojo: REALTO
tiene marca de un tercero en INPI cl. 36 (acta 4637701); pendiente de revisar.

- El wordmark es **"realto"**, siempre en minúscula. Nunca "Realto", nunca "REALTO".
- **EL GESTO DE IDENTIDAD ES "to" EN ÁMBAR** (real + to·dos, por "Lo real,
  para todos"): "real" en crema, "to" en ámbar `var(--brand)`. Es el ÚNICO
  elemento de color del wordmark.
- Chillax 600, `letter-spacing: -0.03em`, sin itálica.

### Técnica del wordmark
El contenedor lleva `aria-label="realto"`. Adentro:
`<span aria-hidden="true">real<span class="wm-to">to</span></span>`.
En el hero de la landing el wordmark es un `<text>` SVG; el "to" es el tspan
`.hero-mesh__text-to`. El favicon (`img/favicon.svg`) es "r" crema + "t"
ámbar en contornos de Chillax.

---

## 2. Tipografía

**Dos familias** en TODAS las páginas (landing, dashboard y documentos):

- **Chillax** (Fontshare) — redondeada, moderna y joven. Wordmark (600),
  titulares y cuerpo. Pesos: 400, 500, 600, 700. **Sin itálicas**: el
  énfasis lo da el color (regla global en `components.css`).
- **JetBrains Mono** (Google) — cifras tabulares (`tabular-nums`), etiquetas
  técnicas, chips, IDs de asset. Pesos: 400, 500.

**Prohibidas en este proyecto:** Zodiak y Switzer (las de lucid), Unbounded,
Geist, Geist Mono, Inter, cualquier serif genérica del sistema.

**Excepción: documentos impresos (decisión del dueño, 03/12/2026).** En los
PDF de formación Chillax queda sólo para el wordmark. El texto corrido va en
**Source Serif 4** y los títulos, tablas, gráficos y rótulos en **Source Sans 3**
(Google Fonts); JetBrains Mono sólo para direcciones web. Se define en
`docs/tokenizacion/src/paper.css`.

Los tokens (`css/tokens.css`) son la fuente de verdad — nunca se define una
`font-family` a mano fuera de ese archivo.

---

## 2b. Alcance de producto

**Decisión del dueño (24/11/2026): por ahora realto tokeniza sólo
Propiedades (real estate) y Franquicias.** Bonos y Acciones salieron de la
landing y del dashboard (`data/*.json`); sus tokens de color quedan en
`tokens.css` por si vuelven. Se suman opciones más adelante.

## 3. Paleta

La única paleta autorizada es la de `css/tokens.css` — "Mercado nocturno":
navy petróleo (`--bg` = `#0E1620`) con tinta crema (`--text-primary` = `#ECE4D0`)
y ámbar de marca (`--brand` = `#E5B24A`). Los cuatro mundos tienen su color
propio (`--world-propiedades`, `--world-bonos`, `--world-acciones`,
`--world-franquicias`).

**No inventar colores nuevos.** Si se necesita un valor nuevo, se agrega como
token en `tokens.css` y desde ahí se usa.

**Excepción: documentos impresos (decisión del dueño, 03/12/2026).** Los PDF
de formación van en **edición papel**: fondo blanco, títulos en azul tinta
(`--ink` #14213A), cuerpo gris carbón y el ámbar sólo como acento (en papel se
oscurece a `--brand` #C68A1E / `--brand-ink` #8F5E08 para que se lea). El
wordmark en papel es "real" en tinta + "to" en ámbar. Los tokens de esa
edición viven en `docs/tokenizacion/src/paper.css`; la web sigue en
"Mercado nocturno".

---

## 4. Voz

Español rioplatense (vos, tenés, agendá), claro, cálido, adulto. Traduce todo
lo técnico al criollo. Menos es más.

**Prohibido:**
- Jerga cripto sin traducir: "wallet", "token", "mintear", "on-chain", "gas",
  "L2", "smart contract". Si el concepto es necesario, se explica en criollo
  o se sustituye ("tu parte digital", "registro público", etc.).
- Montos promocionales concretos ("desde $1000", "gana US$300 al mes").
- Promesas de rendimiento ("rendí un X%", "renta garantizada").
- **AFIRMAR EN PRESENTE ESTADOS REGULATORIOS O DE CUSTODIA QUE TODAVÍA NO
  EXISTEN.** El estado real del proyecto se comunica como proceso ("en
  construcción", "va a", "cada activo pasará por"). Nunca se dice "regulado",
  "custodia bancaria activa", "aprobado por CNV" mientras eso no sea un hecho.

Los compromisos concretos y fechados sí son afirmables ("Primera propiedad ·
Palermo · Q4 2026" es un compromiso, no una afirmación regulatoria).

---

## 5. Doctrina de producto

- **La landing enamora. El dashboard respeta.**
- En el dashboard: el número va primero, cero espectáculo. Un count-up de
  700ms es la única animación aceptable en la hidratación del hero.
- Las animaciones de entrada cinematográficas (mesh, tagline stagger, world
  reveals) viven ÚNICAMENTE en la landing.
- El movimiento es feedback (150–250ms), no decoración. Duraciones definidas
  como tokens (`--transition-fast/base/slow`).
- Respetar `prefers-reduced-motion` en todo lo que se anime.
- El sitio corre sin build — HTML/CSS/JS vanilla + Live Server. No sumar
  bundlers, no sumar frameworks.

---

## 6. Método de trabajo

- **Sprints con prioridades P0/P1/P2**, un bloque a la vez, verificando entre
  bloques antes de seguir.
- Los sprints se piden desde afuera del canon. El canon no cambia salvo
  decisión explícita.
- Cada sprint documenta sus criterios de aceptación y se cumple entero antes
  de darlo por cerrado.
- Todo cambio visible debe verse en Live Server sin errores de consola.
- Los datos del dashboard viven en `data/portfolio.json`. La UI se hidrata,
  nunca se hardcodea.

---

## 7. Estructura del repo

```
/
├── index.html          # Landing pública (pre-login)
├── app.html            # Dashboard (post-login mock)
├── css/
│   ├── tokens.css      # Design tokens — fuente única de verdad
│   ├── components.css  # Wordmark, botones, chips, hero, cards
│   ├── layout.css      # Estructura del dashboard
│   └── landing.css     # Todo lo de landing
├── js/
│   ├── landing.js      # Wordmark del hero, parallax, reveals, captura email
│   ├── efecto.js       # Entrada "Se completa entre todos" del wordmark
│   ├── fondo.js        # Fondo del hero: degradé, luz ámbar tras "to", grano
│   └── app.js          # Render del dashboard desde portfolio.json
├── data/
│   └── portfolio.json  # Datos mock del usuario/portfolio
├── img/
│   ├── favicon.svg     # "r" crema + "t" ámbar sobre navy
│   ├── og.svg          # Open Graph — fuente vectorial
│   └── og.png          # Open Graph 1200×630 rasterizado
└── docs/
    └── tokenizacion/   # Informe + road map de tokenización (ver §9)
        ├── informe-tokenizacion-realto.pdf
        ├── roadmap-tokenizacion-inmuebles.pdf
        └── src/        # Fuente HTML + build.py que genera los documentos
```

## 8. Pendientes conocidos

- `img/og.png` se rasteriza con Playwright: servir el repo, abrir `img/og.svg`
  a 1200×630 y sacar screenshot. En este Mac (macOS 12) anda Playwright de
  Node 1.48 (`npm i playwright@1.48.2`); el de Python nuevo no arranca. Los
  PDF de `docs/tokenizacion/` se exportan igual, pero con
  `chromium.launch({channel:'chrome'})` (el Chrome instalado): el Chromium de
  Playwright 1.48 no dibuja los márgenes de `@page` (encabezado y número de
  página).

- **`--text-muted` — RESUELTO (jul 2026).** Con aprobación del dueño se subió
  de `#6D7D93` a `#899AAF` para pasar WCAG AA (≥4.5) en cuerpo chico sobre las
  cuatro superficies (ratios medidos: 6.33 `--bg`, 5.95 `--bg-1`, 5.47 `--bg-2`,
  4.88 `--bg-3`). El valor anterior sólo cumplía AA-large. Todos los `-ink` de
  mundos y los otros tokens de texto ya pasaban AA.

---

## 9. Documentos vivos de tokenización

`docs/tokenizacion/` guarda la **guía única** `guia-tokenizacion-realto.pdf` (03/12/2026, fuente `src/guia.body.html`): une el informe, el road map y la estrategia, con los mercados comparados y el régimen argentino por dentro. Es el documento de formación del equipo. Los anteriores quedan como archivo:

- **Informe completo** (`informe-tokenizacion-realto.pdf`): panorama de la
  tokenización en el mundo y en Argentina, con casos reales verificados.
- **Road map** (`roadmap-tokenizacion-inmuebles.pdf`): cómo tokenizar un
  activo en Argentina en ocho pasos (desde que el dueño llega a realto hasta la
  vida del activo), con ejemplos reales; el capítulo D cubre franquicias
  (03/12/2026).

Reglas (decisión del dueño, sep 2026):

- **Se actualizan mientras se trabaja sobre realto.** Si una sesión trae data
  nueva sobre tokenización, regulación, proveedores o casos, se incorpora a
  estos documentos y se regeneran los PDF.
- **Todo dato se verifica antes de entrar**, con fuente primaria o dos medios
  serios que coincidan. Lo no confirmado se marca o queda afuera. La
  información no puede fallar: cada auditoría (fuente abierta por dato,
  calificación A–D, veredicto) se registra en
  `docs/tokenizacion/VERIFICACION.md`, y ante cualquier cambio de contenido se
  audita el texto final, no las notas previas.
- **Llevan la identidad de realto** (§1–3) y la voz del canon (§4). El PDF no
  tiene elementos clickeables: las fuentes van como notas numeradas.
- El cómo (editar, generar, exportar a PDF) está en
  `docs/tokenizacion/README.md`.

---

## 10. Preview (mobile + desktop)

**`diseno/preview.html`** (abrir con `./ver.sh`; `./recargar.sh` recarga la
misma pestaña de Chrome) muestra el sitio en mobile 390×844 y desktop
1440×900 lado a lado, con autorecarga y modo presentación con `?p`. Lo sirve
`diseno/_tools/servir.py` (puerto 4176, sin caché).

- **Piso vigente (03/12/2026): una sola versión, realto** (`../index.html`).
  Lo que era la v2 pasó a ser el sitio: Chillax, entrada "Se completa entre
  todos" (`js/efecto.js`), fondo con luz ámbar detrás de "to" y grano
  (`js/fondo.js`), abajo sólo "deslizá ↓". Sin sello Compromiso, sin
  "Manifiesto · 2026", sin "Muy pronto" ni forms por mundo.
- Borrado el 03/12/2026: la Original (lucid, Zodiak + Switzer, punto de la
  "i") y los selectores de exploración (`_tipo`, `_efecto`, `_fondo`).
- Si se exploran versiones nuevas: `diseno/vN-nombre.html` + su `.css`/`.js`,
  enlazan `../css/tokens.css`, usan **sólo el copy de `index.html`** y la 1
  es siempre el sitio actual. Al borrar una versión se borra entera y se
  renumeran las que quedan.
- **Comunicar la tokenización sin tecnicismos de blockchain** (decisión del
  dueño, 24/11/2026): ni en palabras ni en imágenes (bloques, cadenas, nodos,
  redes, píxeles, "gemelo digital"). Ideas cotidianas: un edificio, un local,
  partes iguales, muchos dueños, tu parte, la renta que llega.
