/* Opciones de fondo para la primera pantalla (exploración, nov 2026).
   Lo elige el desplegable #fondo del preview (o ?fondo= en la URL).
     actual     → el plano liso de hoy.
     atmosfera  → degradé leve + una luz ámbar detrás de la parte de marca.
     textura    → atmósfera + grano finísimo de material.
     anclada    → atmósfera + textura + composición cerrada abajo: línea
                  fina, los dos mundos y la flecha (sin la frase, que es la
                  sección siguiente). Combinación elegida con "Se completa".
   No suma datos ni rótulos nuevos. */
(function () {
  var op = null;
  try {
    op = new URLSearchParams(location.search).get('fondo') ||
         (window.parent !== window && parent.document.getElementById('fondo') && parent.document.getElementById('fondo').value) || null;
  } catch (e) {}
  /* elegida (25/11/2026): combinación 1 → "anclada" por defecto en diseno/ */
  if (!op && /\/diseno\//.test(location.pathname)) op = 'anclada';
  if (!op || op === 'actual') return;
  var atm = true, grano = op === 'textura' || op === 'anclada', ancla = op === 'anclada';

  var GRANO = "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .9 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E\")";

  var css = '' +
    '.hero-brand{isolation:isolate;' +
      'background:radial-gradient(120% 85% at 50% 42%, #142033 0%, var(--bg) 62%, #0A1018 100%) !important}' +
    '.hero-mesh{position:relative;z-index:1}' +
    /* la luz: detrás de la parte ámbar, aparece cuando la palabra ya está */
    '.hero-brand::before{content:"";position:absolute;inset:0;z-index:0;pointer-events:none;' +
      'background:radial-gradient(closest-side, rgba(238,168,72,.15), rgba(232,160,70,.05) 55%, transparent);' +
      'width:var(--gw,46vmin);height:var(--gw,46vmin);left:calc(var(--gx,66%) - var(--gw,46vmin)/2);top:calc(var(--gy,50%) - var(--gw,46vmin)/2);' +
      'filter:blur(18px);mix-blend-mode:screen;opacity:0;transition:opacity 1400ms ease-out 200ms}' +
    '.hero-brand.is-fondo-listo::before{opacity:1}' +
    (grano ?
      '.hero-brand::after{content:"";position:absolute;inset:0;z-index:2;pointer-events:none;' +
        'background-image:' + GRANO + ';background-size:220px;opacity:.07;mix-blend-mode:soft-light}' : '') +
    (ancla ?
      
      '.hero-pie{position:absolute;left:clamp(16px,4vw,56px);right:clamp(16px,4vw,56px);bottom:clamp(20px,4vh,40px);z-index:3;' +
        'display:flex;align-items:flex-end;justify-content:space-between;gap:16px;padding-top:18px;' +
        'border-top:1px solid rgba(236,228,208,.1);color:var(--text-secondary);text-align:left;' +
        'opacity:0;transform:translateY(8px);transition:opacity 700ms ease-out 250ms, transform 700ms cubic-bezier(.16,1,.3,1) 250ms}' +
      '.hero-brand.is-fondo-listo .hero-pie{opacity:1;transform:none}' +
      '.hero-pie{align-items:center}' +
      '.hero-pie__mundos{font-family:var(--font-mono);font-size:11px;letter-spacing:.16em;text-transform:uppercase}' +
      '.hero-pie__bajar{font-size:16px;line-height:1;color:var(--text-primary);text-decoration:none;padding:6px 0 6px 12px;animation:hero-hint-bounce 1.8s var(--ease) infinite}' +
      '.hero-pie__bajar:hover{color:var(--brand)}' : '');
  if (!atm) return;
  document.write('<style id="fondo-override">' + css + '</style>');

  function listo(hero) {
    var to = hero.querySelector('.hero-mesh__text-to');
    if (to) {
      var r = to.getBoundingClientRect(), h = hero.getBoundingClientRect();
      var lado = Math.max(r.width * 2.4, r.height * 2.6);
      hero.style.setProperty('--gx', (r.left - h.left + r.width / 2) + 'px');
      hero.style.setProperty('--gy', (r.top - h.top + r.height * 0.55) + 'px');
      hero.style.setProperty('--gw', Math.max(lado, 220) + 'px');
    }
    hero.classList.add('is-fondo-listo');
  }

  document.addEventListener('DOMContentLoaded', function () {
    var hero = document.querySelector('.hero-brand');
    if (!hero) return;
    /* (25/11/2026) el dueño sacó la línea y "Propiedades · Franquicias":
       la primera pantalla queda sólo con el nombre, la luz y "deslizá". */
    if (hero.classList.contains('is-materialized')) return listo(hero);
    new MutationObserver(function (m, o) {
      if (hero.classList.contains('is-materialized')) { o.disconnect(); setTimeout(function () { listo(hero); }, 120); }
    }).observe(hero, { attributes: true, attributeFilter: ['class'] });
    addEventListener('resize', function () { if (hero.classList.contains('is-fondo-listo')) listo(hero); });
  });
})();
