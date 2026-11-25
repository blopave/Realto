/* Opciones de efecto de entrada del wordmark (exploración, nov 2026).
   Lo elige el desplegable #efecto del preview (o ?efecto= en la URL).
   "ensamble" es el efecto propio de cada versión (partes que forman la
   palabra, el original); el resto lo dibuja este archivo sobre el mismo
   <text> final. Todas parten de la misma idea —muchas partes forman algo
   real— y terminan en la tipografía limpia.

   Familia "fracciones": la palabra se corta en piezas de verdad (clipPath
   sobre copias del texto), una por mitad de letra: los cortes entre letras
   caen en el aire, así no hay astillas, y las dos mitades de cada letra se
   pisan unos px para que no quede costura al encajar. El azar es con semilla:
   cada carga se ve igual. */
(function () {
  var ef = null;
  try {
    ef = new URLSearchParams(location.search).get('efecto') ||
         (window.parent !== window && parent.document.getElementById('efecto') && parent.document.getElementById('efecto').value) || null;
  } catch (e) {}
  /* elegida (25/11/2026): "Se completa entre todos" por defecto */
  window.__efecto = ef || 'completa';

  var NS = 'http://www.w3.org/2000/svg';
  var EXPO = 'cubic-bezier(0.16, 1, 0.3, 1)';
  var ENCAJE = 'cubic-bezier(0.34, 1.32, 0.64, 1)';   /* rebote corto, un solo sobrepaso */

  /* azar con semilla (mulberry32) */
  var semilla = 20261125;
  function rnd(a, b) {
    semilla |= 0; semilla = semilla + 0x6D2B79F5 | 0;
    var t = Math.imul(semilla ^ semilla >>> 15, 1 | semilla);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return a + (((t ^ t >>> 14) >>> 0) / 4294967296) * (b - a);
  }

  function fin(c, ms) {
    setTimeout(function () { c.heroEl.classList.add('is-assembled', 'is-materialized'); }, ms);
  }
  function mostrar(el) { el.classList.add('hero-fx'); }
  function copia(c) {
    var t = c.textEl.cloneNode(true);
    t.style.visibility = ''; mostrar(t);
    var g = document.createElementNS(NS, 'g'); g.appendChild(t); mostrar(g);
    return g;
  }
  function recortar(c, id, forma) {
    var cp = document.createElementNS(NS, 'clipPath'); cp.setAttribute('id', id);
    cp.appendChild(forma);
    var g = copia(c); g.setAttribute('clip-path', 'url(#' + id + ')');
    return { cp: cp, g: g };
  }
  function poligono(pts) {
    var p = document.createElementNS(NS, 'polygon');
    p.setAttribute('points', pts.map(function (q) { return q[0].toFixed(1) + ',' + q[1].toFixed(1); }).join(' '));
    return p;
  }
  /* Cierre común: el texto real aparece debajo de las piezas ya quietas y
     recién después se sacan las piezas — nunca hay un cuadro vacío. */
  function cerrar(c, piezas, ms, extra) {
    c.textEl.style.visibility = 'hidden';
    setTimeout(function () { c.textEl.style.visibility = ''; mostrar(c.textEl); }, ms);
    setTimeout(function () {
      piezas.forEach(function (p) { p.remove(); });
      (extra || []).forEach(function (p) { p.remove(); });
    }, ms + 60);
    fin(c, ms - 200);
  }

  /* Caja de cada letra, con la parte de marca marcada. */
  function letras(c) {
    var t = c.textEl, n = t.getNumberOfChars(), out = [];
    for (var i = 0; i < n; i++) {
      var e = t.getExtentOfChar(i);
      out.push({ x0: e.x, x1: e.x + e.width, marca: e.x + e.width / 2 >= c.brandX });
    }
    return out;
  }

  /* Dos mitades por letra con un corte diagonal; los bordes verticales van
     al medio del aire entre letras. */
  function mitades(c, pref) {
    var b = c.box, L = letras(c), pad = 80, sol = 7, out = [], defs = document.createDocumentFragment();
    var top = b.y - pad, bot = b.y + b.h + pad;
    L.forEach(function (l, i) {
      var x0 = i === 0 ? b.x - pad : (L[i - 1].x1 + l.x0) / 2;
      var x1 = i === L.length - 1 ? b.x + b.w + pad : (l.x1 + L[i + 1].x0) / 2;
      var mid = b.y + b.h * rnd(0.5, 0.64), incl = rnd(-0.16, 0.16) * b.h;
      var yl = mid - incl, yr = mid + incl;
      [[[x0, top], [x1, top], [x1, yr + sol], [x0, yl + sol]],
       [[x0, yl], [x1, yr], [x1, bot], [x0, bot]]].forEach(function (pts, h) {
        var r = recortar(c, pref + i + '_' + h, poligono(pts));
        defs.appendChild(r.cp); defs.appendChild(r.g);
        out.push({ g: r.g, i: i, h: h, marca: l.marca, cx: (x0 + x1) / 2, cy: h ? (mid + bot) / 2 : (top + mid) / 2 });
      });
    });
    c.svg.appendChild(defs);
    return out;
  }

  var EFECTOS = {
    /* Fracciones que encajan (afinado): cada letra en dos mitades que llegan
       una desde arriba y otra desde abajo y encajan con un rebote corto, en
       orden de lectura; la parte de marca llega última, con una pausa. */
    fracciones: function (c) {
      var P = mitades(c, 'fxf'), t = 0, DUR = 620;
      var nNormal = P.filter(function (p) { return !p.marca; }).length / 2;
      P.forEach(function (p) {
        var dir = p.h ? 1 : -1;
        var delay = p.i * 75 + (p.marca ? 140 : 0) + p.h * 30;
        t = Math.max(t, delay);
        p.g.animate([
          { transform: 'translate(' + rnd(-26, 26).toFixed(0) + 'px,' + (dir * rnd(70, 110)).toFixed(0) + 'px) rotate(' + (dir * rnd(2, 7)).toFixed(1) + 'deg)', opacity: 0 },
          { opacity: 1, offset: 0.3 },
          { transform: 'none', opacity: 1 }
        ], { duration: DUR, delay: delay, easing: ENCAJE, fill: 'both' });
      });
      cerrar(c, P.map(function (p) { return p.g; }), t + DUR + 40);
    },

    /* Encastre: la palabra se lee desde el primer cuadro, apenas abierta
       en sus fracciones (mitades separadas, letras corridas del centro), y
       se cierra sola. Lo más quieto de la familia. */
    encastre: function (c) {
      var P = mitades(c, 'fxe'), mx = c.box.x + c.box.w / 2, t = 0, DUR = 760;
      P.forEach(function (p) {
        var dx = (p.cx - mx) * 0.07, dy = (p.h ? 1 : -1) * c.box.h * (p.marca ? 0.16 : 0.1);
        var delay = 120 + Math.abs(p.cx - mx) / c.box.w * 160 + (p.marca ? 120 : 0);
        t = Math.max(t, delay);
        p.g.animate([
          { transform: 'translate(' + dx.toFixed(1) + 'px,' + dy.toFixed(1) + 'px)', opacity: 0 },
          { opacity: 1, offset: 0.12 },
          { transform: 'none', opacity: 1 }
        ], { duration: DUR, delay: delay, easing: EXPO, fill: 'both' });
      });
      cerrar(c, P.map(function (p) { return p.g; }), t + DUR - 120);
    },

    /* Mosaico: el ensamble original, pero con fracciones grandes de la
       letra real en vez de puntitos. Llegan de cerca, en orden de lectura,
       y al juntarse la palabra queda entera. */
    mosaico: function (c) {
      var b = c.box, filas = 4, lado = b.h / filas, cols = Math.ceil(b.w / lado);
      /* solo las fracciones que caen sobre alguna letra */
      var L = letras(c);
      function tinta(x0) { return L.some(function (l) { return l.x1 > x0 && l.x0 < x0 + lado; }); }
      var defs = document.createDocumentFragment(), P = [], k = 0, cx0 = c.w / 2, cy0 = c.h / 2;
      for (var f = 0; f < filas; f++) for (var q = 0; q < cols; q++) {
        var x = b.x + q * lado, y = b.y + f * lado;
        if (!tinta(x)) continue;
        var r = document.createElementNS(NS, 'rect');
        r.setAttribute('x', (x - 3).toFixed(1)); r.setAttribute('y', (y - 3).toFixed(1));
        r.setAttribute('width', (lado + 6).toFixed(1)); r.setAttribute('height', (lado + 6).toFixed(1));
        var R = recortar(c, 'fxm' + (k++), r);
        defs.appendChild(R.cp); defs.appendChild(R.g);
        P.push({ g: R.g, x: x + lado / 2, y: y + lado / 2 });
      }
      c.svg.appendChild(defs);
      var t = 0, DUR = 820;
      P.forEach(function (p) {
        var ang = Math.atan2(p.y - cy0, p.x - cx0) + rnd(-0.6, 0.6), rad = rnd(0.12, 0.34) * c.h;
        var delay = (p.x - b.x) / b.w * 480 + rnd(0, 110) + (p.x >= c.brandX ? 90 : 0);
        t = Math.max(t, delay);
        p.g.style.transformBox = 'fill-box'; p.g.style.transformOrigin = 'center';
        p.g.animate([
          { transform: 'translate(' + (Math.cos(ang) * rad).toFixed(0) + 'px,' + (Math.sin(ang) * rad).toFixed(0) + 'px) scale(.55) rotate(' + rnd(-14, 14).toFixed(0) + 'deg)', opacity: 0 },
          { opacity: 1, offset: 0.25 },
          { transform: 'none', opacity: 1 }
        ], { duration: DUR, delay: delay, easing: EXPO, fill: 'both' });
      });
      cerrar(c, P.map(function (p) { return p.g; }), t + DUR - 60);
    },

    /* Se completa entre todos: la palabra está desde el primer cuadro como
       contorno, y se va llenando por fracciones en orden salteado (como
       muchas personas sumando su parte); la parte de marca cierra. */
    completa: function (c) {
      var contorno = c.textEl.cloneNode(true);
      contorno.style.visibility = ''; mostrar(contorno);
      contorno.style.fill = 'none';
      contorno.style.stroke = 'var(--text-primary)';
      contorno.style.strokeOpacity = '0.4';
      contorno.style.strokeWidth = (c.box.h / 170).toFixed(1);
      contorno.querySelectorAll('.hero-mesh__text-to').forEach(function (s) { s.style.fill = 'none'; s.style.stroke = 'var(--brand)'; });
      c.svg.appendChild(contorno);
      contorno.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 260, fill: 'both' });
      var P = mitades(c, 'fxc');
      var normal = P.filter(function (p) { return !p.marca; }), marca = P.filter(function (p) { return p.marca; });
      normal.sort(function () { return rnd(-1, 1); });
      var orden = normal.concat(marca), t = 0, PASO = 80, DUR = 420;
      orden.forEach(function (p, n) {
        var delay = 260 + n * PASO + (p.marca ? 120 : 0);
        t = Math.max(t, delay);
        p.g.style.transformBox = 'fill-box'; p.g.style.transformOrigin = 'center';
        p.g.animate([
          { transform: 'scale(.9)', opacity: 0 },
          { transform: 'none', opacity: 1 }
        ], { duration: DUR, delay: delay, easing: ENCAJE, fill: 'both' });
      });
      cerrar(c, P.map(function (p) { return p.g; }), t + DUR + 20, [contorno]);
    }
  };

  window.heroEfecto = function (nombre, c) {
    var f = EFECTOS[nombre];
    if (!f) return false;
    c.svg.querySelectorAll('.hero-mesh__cell').forEach(function (n) { n.remove(); });
    var bb = c.textEl.getBBox();
    c.box = { x: bb.x, y: bb.y, w: bb.width, h: bb.height };
    f(c);
    return true;
  };
})();
