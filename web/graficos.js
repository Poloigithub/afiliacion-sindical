/* Gráficos SVG de la web (sin dependencias).
 * Tipos: lineas (con banda de IC), barras (horizontales con IC), grupos (barras agrupadas),
 * puntos (ranking o efectos con IC; color por punto con `col` y punto vacío con `hueco`). Todos con tooltip al pasar el ratón o tocar.
 * Datos: window.DATOS (web/datos.js), generado por src/10_web.py. */
(function () {
  const NS = "http://www.w3.org/2000/svg";
  const css = (v) => getComputedStyle(document.documentElement).getPropertyValue(v).trim();
  const color = (i) => css(`--serie-${i + 1}`);
  const fmt = (v, dec = 1) => (v == null ? "—" : v.toLocaleString("es-ES", { minimumFractionDigits: dec, maximumFractionDigits: dec }));
  const fmtN = (n) => (n == null ? "" : n.toLocaleString("es-ES"));

  const tip = document.createElement("div");
  tip.className = "tooltip";
  tip.setAttribute("role", "status");
  document.body.appendChild(tip);
  function mostrar(ev, html) {
    tip.innerHTML = html;
    tip.style.opacity = 1;
    const p = ev.touches ? ev.touches[0] : ev;
    const x = Math.min(p.clientX + 14, window.innerWidth - tip.offsetWidth - 8);
    const y = Math.max(p.clientY - tip.offsetHeight - 12, 8);
    tip.style.left = x + "px";
    tip.style.top = y + "px";
  }
  const ocultar = () => (tip.style.opacity = 0);

  function el(tag, attrs, parent) {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function texto(parent, x, y, t, attrs = {}) {
    const e = el("text", Object.assign({ x, y }, attrs), parent);
    e.textContent = t;
    return e;
  }
  // Ancho real del contenedor: el texto se mantiene a su tamaño en columnas y en móvil
  const medir = (cont) => Math.max(280, Math.round(cont.getBoundingClientRect().width) || 720);
  function lienzo(cont, alto, etiqueta, anchoFijo) {
    cont.innerHTML = "";
    const ancho = anchoFijo || medir(cont);
    const svg = el("svg", { viewBox: `0 0 ${ancho} ${alto}`, role: "img", "aria-label": etiqueta || "" }, cont);
    return { svg, ancho };
  }
  function leyenda(cont, nombres, colores) {
    const l = document.createElement("div");
    l.className = "leyenda";
    nombres.forEach((n, i) => {
      const s = document.createElement("span");
      s.innerHTML = `<i style="background:${colores[i]}"></i>${n}`;
      l.appendChild(s);
    });
    cont.prepend(l);
  }
  const ticks = (max, paso) => { const t = []; for (let v = 0; v <= max + 1e-9; v += paso) t.push(v); return t; };
  const pasoBonito = (max) => (max > 60 ? 20 : max > 30 ? 10 : max > 12 ? 5 : max > 6 ? 2 : 1);
  // Duplica el paso hasta que haya al menos 48 px entre marcas
  const pasoAncho = (rango, px, paso) => {
    while (paso && px > 0 && paso < rango && px / (rango / paso) < 48) paso *= 2;
    return paso;
  };
  const avisoTxt = (d) => (d.w ? '<br><span class="aviso">menos de 100 casos: poco fiable</span>' : "");
  const icTxt = (d) => (d.lo != null ? `<br>IC 95 %: ${fmt(d.lo)}–${fmt(d.hi)}` : "");
  const nTxt = (d) => (d.n != null ? `<br>n = ${fmtN(d.n)}` : "");

  /* ---------- Líneas con banda ---------- */
  function lineas(cont, series, o = {}) {
    const alto = o.alto || 340, m = { t: 16, r: 110, b: 34, l: 44 };
    const { svg, ancho } = lienzo(cont, alto, o.etiqueta);
    const pts = series.flatMap((s) => s.puntos);
    const xs = pts.map((p) => p.x);
    const x0 = o.xmin ?? Math.min(...xs), x1 = o.xmax ?? Math.max(...xs);
    const ymax = o.ymax ?? Math.ceil(Math.max(...pts.map((p) => p.hi ?? p.y)) / 5) * 5;
    const ymin = o.ymin ?? 0;
    const X = (v) => m.l + ((v - x0) / (x1 - x0)) * (ancho - m.l - m.r);
    const Y = (v) => alto - m.b - ((v - ymin) / (ymax - ymin)) * (alto - m.t - m.b);
    const paso = o.paso || pasoBonito(ymax - ymin);
    for (let v = ymin; v <= ymax + 1e-9; v += paso) {
      el("line", { x1: m.l, x2: ancho - m.r, y1: Y(v), y2: Y(v), class: "rejilla" }, svg);
      texto(svg, m.l - 6, Y(v) + 4, fmt(v, 0) + (o.unidad ?? " %"), { class: "eje", "text-anchor": "end" });
    }
    const xt = o.xticks || [...new Set(xs)].sort((a, b) => a - b);
    xt.forEach((v) => texto(svg, X(v), alto - m.b + 18, o.xfmt ? o.xfmt(v) : v, { class: "eje", "text-anchor": "middle" }));
    (o.marcas || []).forEach((mk) => {
      el("line", { x1: X(mk.x), x2: X(mk.x), y1: m.t, y2: alto - m.b, class: "marca" }, svg);
      texto(svg, X(mk.x) + 4, m.t + 10, mk.t, { class: "eje nota" });
    });
    const cols = series.map((s, i) => s.color || color(o.colores ? o.colores[i] : i));
    const finales = [];
    series.forEach((s, i) => {
      const c = cols[i];
      const tramos = [];
      let actual = [];
      s.puntos.forEach((p, j) => {
        if (j && o.cortes && o.cortes.some((k) => s.puntos[j - 1].x < k && p.x > k)) { tramos.push(actual); actual = []; }
        actual.push(p);
      });
      tramos.push(actual);
      tramos.forEach((t) => {
        if (t[0].lo != null && !o.sinBanda) {
          const d = t.map((p, k) => `${k ? "L" : "M"}${X(p.x)},${Y(p.hi)}`).join("") +
            t.slice().reverse().map((p) => `L${X(p.x)},${Y(p.lo)}`).join("") + "Z";
          el("path", { d, fill: c, "fill-opacity": 0.13, stroke: "none" }, svg);
        }
        el("path", { d: t.map((p, k) => `${k ? "L" : "M"}${X(p.x)},${Y(p.y)}`).join(""), fill: "none", stroke: c,
          "stroke-width": 2.2, "stroke-linejoin": "round" }, svg);
      });
      s.puntos.forEach((p) => {
        const g = el("g", { class: "punto" }, svg);
        el("circle", { cx: X(p.x), cy: Y(p.y), r: 14, fill: "transparent" }, g);
        el("circle", { cx: X(p.x), cy: Y(p.y), r: 4, fill: c, stroke: css("--fondo"), "stroke-width": 2 }, g);
        const html = `<b>${s.nombre}</b><br>${o.xfmt ? o.xfmt(p.x) : p.x}: <b>${fmt(p.y)}${o.unidad ?? " %"}</b>` +
          (p.lo != null && !o.sinBanda ? `<br>${o.bandaTxt || "IC 95 %"}: ${fmt(p.lo)}–${fmt(p.hi)}` : "") +
          (p.n != null ? `<br>${o.nTxt || "n"} = ${fmtN(p.n)}` : "") + (p.puesto ? `<br>Puesto ${p.puesto} de ${p.paises}` : "");
        g.addEventListener("mousemove", (e) => mostrar(e, html));
        g.addEventListener("touchstart", (e) => mostrar(e, html), { passive: true });
        g.addEventListener("mouseleave", ocultar);
      });
      const ult = s.puntos[s.puntos.length - 1];
      if (o.etiquetas !== false) finales.push({ x: X(ult.x) + 8, y: Y(ult.y) + 4, t: `${fmt(ult.y)}${o.unidad ?? " %"}` });
    });
    // Etiquetas finales sin solaparse (mínimo 15 px entre ellas)
    finales.sort((a, b) => a.y - b.y).forEach((f, i, arr) => { if (i && f.y - arr[i - 1].y < 15) f.y = arr[i - 1].y + 15; });
    finales.forEach((f) => texto(svg, f.x, f.y, f.t, { class: "valor" }));
    leyenda(cont, series.map((s) => s.nombre), cols);
  }

  /* ---------- Barras horizontales con IC ---------- */
  function barras(cont, datos, o = {}) {
    const ancho0 = medir(cont);
    // En pantallas estrechas la etiqueta va encima de la barra en vez de a la izquierda
    const arriba = (o.izq || 210) > ancho0 * 0.42;
    const sube = arriba ? 16 : 0;
    const fila = (o.fila || 30) + sube, m = { t: 6, r: 80, b: 26, l: arriba ? 4 : o.izq || 210 };
    const alto = m.t + m.b + datos.length * fila;
    const { svg, ancho } = lienzo(cont, alto, o.etiqueta, ancho0);
    const vmax = o.max ?? Math.ceil(Math.max(...datos.map((d) => d.hi ?? d.v)) / 5) * 5;
    const X = (v) => m.l + (v / vmax) * (ancho - m.l - m.r);
    const paso = pasoAncho(vmax, ancho - m.l - m.r, o.paso || pasoBonito(vmax));
    ticks(vmax, paso).forEach((v) => {
      el("line", { x1: X(v), x2: X(v), y1: m.t, y2: alto - m.b, class: "rejilla" }, svg);
      texto(svg, X(v), alto - m.b + 16, fmt(v, 0) + (o.unidad ?? " %"), { class: "eje", "text-anchor": "middle" });
    });
    datos.forEach((d, i) => {
      const y0 = m.t + i * fila, y = y0 + sube;
      const g = el("g", { class: "barra" }, svg);
      el("rect", { x: 0, y: y0, width: ancho, height: fila, fill: "transparent" }, g);
      if (arriba) texto(g, m.l, y0 + 13, d.l, { class: "etiqueta" });
      else texto(g, m.l - 8, y + (fila - sube) / 2 + 4, d.l, { class: "etiqueta", "text-anchor": "end" });
      const c = d.destacar ? color(1) : color(o.color ?? 0);
      const fb = fila - sube;
      el("rect", { x: m.l, y: y + fb * 0.2, width: Math.max(0, X(d.v) - m.l), height: fb * 0.6, rx: 3, fill: c,
        "fill-opacity": d.w ? 0.35 : 1 }, g);
      if (d.lo != null) el("line", { x1: X(d.lo), x2: X(d.hi), y1: y + fb / 2, y2: y + fb / 2, class: "ic" }, g);
      texto(g, X(Math.max(d.v, d.hi ?? d.v)) + 6, y + fb / 2 + 4, fmt(d.v) + (o.unidad ?? " %") + (d.w ? " *" : ""),
        { class: "valor" });
      const html = `<b>${d.l}</b><br>${o.que || "Afiliados"}: <b>${fmt(d.v)}${o.unidad ?? " %"}</b>${icTxt(d)}${nTxt(d)}${avisoTxt(d)}`;
      g.addEventListener("mousemove", (e) => mostrar(e, html));
      g.addEventListener("touchstart", (e) => mostrar(e, html), { passive: true });
      g.addEventListener("mouseleave", ocultar);
    });
  }

  /* ---------- Barras agrupadas (2-3 series) ---------- */
  function grupos(cont, datos, o = {}) {
    const ancho0 = medir(cont);
    const arriba = (o.izq || 210) > ancho0 * 0.42;
    const sube = arriba ? 18 : 0;
    const ns = datos.series.length, alto_b = o.altoBarra || 16, sep = 14;
    const fila = ns * alto_b + sep + sube, m = { t: 6, r: 90, b: 26, l: arriba ? 4 : o.izq || 210 };
    const alto = m.t + m.b + datos.categorias.length * fila;
    const { svg, ancho } = lienzo(cont, alto, o.etiqueta, ancho0);
    const todos = datos.series.flatMap((s) => s.valores);
    const vmax = o.max ?? Math.ceil(Math.max(...todos.map((d) => d.hi ?? d.v)) / 5) * 5;
    const X = (v) => m.l + (v / vmax) * (ancho - m.l - m.r);
    ticks(vmax, pasoAncho(vmax, ancho - m.l - m.r, o.paso || pasoBonito(vmax))).forEach((v) => {
      el("line", { x1: X(v), x2: X(v), y1: m.t, y2: alto - m.b, class: "rejilla" }, svg);
      texto(svg, X(v), alto - m.b + 16, fmt(v, 0) + " %", { class: "eje", "text-anchor": "middle" });
    });
    const cols = datos.series.map((_, i) => color(o.colores ? o.colores[i] : i));
    datos.categorias.forEach((cat, i) => {
      const yc = m.t + i * fila, y0 = yc + sube;
      if (arriba) texto(svg, m.l, yc + 13, cat, { class: "etiqueta" });
      else texto(svg, m.l - 8, y0 + (ns * alto_b) / 2 + 4, cat, { class: "etiqueta", "text-anchor": "end" });
      datos.series.forEach((s, j) => {
        const d = s.valores[i];
        if (!d || d.v == null) return;
        const y = y0 + j * alto_b;
        const g = el("g", { class: "barra" }, svg);
        el("rect", { x: m.l, y, width: ancho - m.l, height: alto_b, fill: "transparent" }, g);
        el("rect", { x: m.l, y: y + 1, width: Math.max(0, X(d.v) - m.l), height: alto_b - 2, rx: 2, fill: cols[j],
          "fill-opacity": d.w ? 0.35 : 1 }, g);
        if (d.lo != null) el("line", { x1: X(d.lo), x2: X(d.hi), y1: y + alto_b / 2, y2: y + alto_b / 2, class: "ic" }, g);
        texto(g, X(Math.max(d.v, d.hi ?? d.v)) + 5, y + alto_b / 2 + 4, fmt(d.v) + " %" + (d.w ? " *" : ""), { class: "valor pequeno" });
        const html = `<b>${cat}</b> · ${s.nombre}<br><b>${fmt(d.v)} %</b>${icTxt(d)}${nTxt(d)}${avisoTxt(d)}`;
        g.addEventListener("mousemove", (e) => mostrar(e, html));
        g.addEventListener("touchstart", (e) => mostrar(e, html), { passive: true });
        g.addEventListener("mouseleave", ocultar);
      });
    });
    leyenda(cont, datos.series.map((s) => s.nombre), cols);
  }

  /* ---------- Puntos con IC (ranking, efectos, brechas) ---------- */
  function puntos(cont, datos, o = {}) {
    const ancho0 = medir(cont);
    const arriba = (o.izq || 150) > ancho0 * 0.42;
    const sube = arriba ? 14 : 0;
    const fila = (o.fila || 22) + sube, m = { t: 6, r: 70, b: 26, l: arriba ? 4 : o.izq || 150 };
    const alto = m.t + m.b + datos.length * fila;
    const { svg, ancho } = lienzo(cont, alto, o.etiqueta, ancho0);
    const vals = datos.flatMap((d) => [d.v, d.lo ?? d.v, d.hi ?? d.v]);
    const vmin = o.min ?? Math.min(0, Math.floor(Math.min(...vals) / 5) * 5);
    const vmax = o.max ?? Math.ceil(Math.max(...vals) / 5) * 5;
    const log = !!o.log;
    const T = (v) => (log ? Math.log(v) : v);
    const X = (v) => m.l + ((T(v) - T(vmin)) / (T(vmax) - T(vmin))) * (ancho - m.l - m.r);
    const tk = o.ticks || ticks(vmax - vmin, pasoAncho(vmax - vmin, ancho - m.l - m.r, o.paso || pasoBonito(vmax - vmin))).map((v) => v + vmin);
    tk.forEach((v) => {
      el("line", { x1: X(v), x2: X(v), y1: m.t, y2: alto - m.b, class: v === (o.ref ?? 0) ? "ref" : "rejilla" }, svg);
      texto(svg, X(v), alto - m.b + 16, fmt(v, log ? 1 : 0) + (o.unidad ?? ""), { class: "eje", "text-anchor": "middle" });
    });
    datos.forEach((d, i) => {
      const y0 = m.t + i * fila, y = y0 + sube + (fila - sube) / 2;
      const g = el("g", { class: "barra" }, svg);
      el("rect", { x: 0, y: y0, width: ancho, height: fila, fill: "transparent" }, g);
      const c = d.destacar ? color(1) : color(d.col ?? 0);
      const clase = "etiqueta" + (d.destacar ? " destacada" : "");
      if (arriba) texto(g, m.l, y0 + 12, d.l, { class: clase });
      else texto(g, m.l - 8, y + 4, d.l, { class: clase, "text-anchor": "end" });
      if (d.lo != null) el("line", { x1: X(Math.max(d.lo, vmin)), x2: X(Math.min(d.hi, vmax)), y1: y, y2: y, stroke: c, "stroke-opacity": 0.45, "stroke-width": 2.5 }, g);
      // d.hueco: punto vacío (estudio fuera de la serie principal)
      el("circle", { cx: X(d.v), cy: y, r: d.destacar ? 6 : 4.5, fill: d.hueco ? css("--fondo") : c, "fill-opacity": d.w ? 0.35 : 1,
        stroke: d.hueco ? c : css("--fondo"), "stroke-width": d.hueco ? 2 : 1.5 }, g);
      texto(g, X(Math.max(d.v, d.hi ?? d.v)) + 7, y + 4, (o.signo && d.v > 0 ? "+" : "") + fmt(d.v, o.dec ?? 1) + (o.unidad ?? ""),
        { class: "valor pequeno" + (d.destacar ? " destacada" : "") });
      const html = `<b>${d.l}</b><br>${o.que || "Valor"}: <b>${(o.signo && d.v > 0 ? "+" : "") + fmt(d.v, o.dec ?? 1)}${o.unidad ?? ""}</b>` +
        (d.lo != null ? `<br>IC 95 %: ${fmt(d.lo, o.dec ?? 1)}–${fmt(d.hi, o.dec ?? 1)}` : "") + nTxt(d) +
        (d.extra ? `<br>${d.extra}` : "") + avisoTxt(d);
      g.addEventListener("mousemove", (e) => mostrar(e, html));
      g.addEventListener("touchstart", (e) => mostrar(e, html), { passive: true });
      g.addEventListener("mouseleave", ocultar);
    });
  }

  window.GRAFICOS = { lineas, barras, grupos, puntos, fmt, color };
  document.addEventListener("touchstart", (e) => { if (!e.target.closest("svg")) ocultar(); }, { passive: true });
})();
