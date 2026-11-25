/* Selector de tipografía del preview (exploración, nov 2026).
   Si la página está dentro de diseno/preview.html, lee la tipografía elegida
   en el desplegable #tipo y la aplica a toda la página: display y cuerpo en la
   misma familia, sin itálicas (el énfasis lo da el color). Fuera del preview
   no hace nada: el sitio real sigue con el canon (Zodiak + Switzer). */
(function () {
  /* Elegida (25 nov 2026): Chillax. Las demás de la exploración salieron. */
  var FUENTES = {
    chillax:   { fam: 'Chillax',           fs: 'chillax@400,500,600,700',                    w: 600 }
  };
  var clave = null;
  try {
    var q = new URLSearchParams(location.search).get('tipo');
    var sel = window.parent !== window && parent.document.getElementById('tipo');
    clave = q || (sel && sel.value) || null;
    /* las versiones de diseno/ abiertas sueltas también van en Chillax */
    if (!clave && /\/diseno\//.test(location.pathname)) clave = 'chillax';
  } catch (e) {}
  var f = clave && FUENTES[clave];
  if (!f) return;
  var href = f.g ? 'https://fonts.googleapis.com/css2?family=' + f.g + '&display=swap'
                 : 'https://api.fontshare.com/v2/css?f[]=' + f.fs + '&display=swap';
  var fam = "'" + f.fam + "', -apple-system, sans-serif";
  /* document.write: la hoja queda bloqueante, así el armado del wordmark
     (canvas) ya encuentra la fuente declarada. */
  document.write('<link rel="stylesheet" href="' + href + '">');
  document.write('<style id="tipo-override">' +
    ':root{--font-display:' + fam + ' !important;--font-body:' + fam + ' !important;--tipo-w:' + f.w + '}' +
    '*,*::before,*::after{font-style:normal !important}' +
    '.hero-mesh__text{font-family:' + fam + ' !important;font-weight:' + f.w + ' !important}' +
    '.wordmark,.site-header__wordmark,.site-footer__wordmark,[class*="__wm"],[class*="-wm"]{font-family:' + fam + ' !important;font-weight:' + f.w + ' !important;letter-spacing:-0.03em}' +
    'h1,h2,h3{letter-spacing:-0.02em}' +
    '.tagline__word{margin-right:0 !important}' +
  '</style>');
  window.__heroFont = f.w + ' 500px "' + f.fam + '", sans-serif';
  document.documentElement.dataset.tipo = clave;
})();
