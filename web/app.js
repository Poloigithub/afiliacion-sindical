/* Dibuja los gráficos de la página con window.DATOS y window.GRAFICOS. */
(function () {
  const D = window.DATOS, G = window.GRAFICOS, $ = (id) => document.getElementById(id);
  const fmt = G.fmt;

  function botones(id, opciones, alElegir) {
    const cont = $(id);
    cont.querySelectorAll("button").forEach((b) => b.remove());
    opciones.forEach(([clave, texto], i) => {
      const b = document.createElement("button");
      b.textContent = texto;
      b.setAttribute("aria-pressed", i === 0);
      b.onclick = () => {
        cont.querySelectorAll("button").forEach((x) => x.setAttribute("aria-pressed", x === b));
        alElegir(clave);
      };
      cont.appendChild(b);
    });
    alElegir(opciones[0][0]);
  }
  function tabla(id, cabecera, filas) {
    $(id).innerHTML = `<table class="datos"><thead><tr>${cabecera.map((c) => `<th>${c}</th>`).join("")}</tr></thead>` +
      `<tbody>${filas.map((f) => `<tr>${f.map((c) => `<td>${c}</td>`).join("")}</tr>`).join("")}</tbody></table>`;
  }

  function dibujar() {
    // 1. Evolución
    G.lineas($("g-evolucion"), D.evolucion, { cortes: [2012], xticks: [2002, 2004, 2006, 2008, 2010, 2012, 2014, 2016, 2018, 2020, 2023],
      marcas: [{ x: 2020, t: "autocumpl." }], ymax: 25, etiqueta: "Evolución de la afiliación sindical en España" });
    // Serie CIS
    G.puntos($("g-cis-serie"), D.cis_serie, { min: 0, max: 35, paso: 5, unidad: " %", que: "Afiliados", izq: 290, fila: 26, ref: -1 });
    botones("b-cis-grupos", Object.keys(D.cis_grupos).map((k) => [k, k]), (k) => {
      const d = D.cis_grupos[k];
      G.grupos($("g-cis-grupos"), { categorias: d.categorias, series: d.series.map((s) => ({ nombre: s.nombre,
        valores: s.valores.map((v) => v || { v: null }) })) }, { izq: 200, max: 45 });
    });
    const pc = (v) => (v == null ? "—" : fmt(v) + " %");
    tabla("t-cis-perfil", ["Rasgo", "Afiliados A1", "Asalariados A1", "Afiliados A2", "Asalariados A2"],
      D.cis_perfil.map((r) => [r.rasgo, `<b>${pc(r.af_A1)}</b>`, pc(r.as_A1), `<b>${pc(r.af_A2)}</b>`, pc(r.as_A2)]));
    // 2. Desafiliación
    G.lineas($("g-desafiliacion"), D.desafiliacion, { cortes: [2012], ymax: 25,
      xticks: [2002, 2006, 2010, 2014, 2018, 2023], etiqueta: "Afiliados actuales y antiguos" });
    // 3. Grupos
    // Selector de periodo (por defecto el más reciente) en las secciones de tasas por grupo
    const per = { quienes: D.periodos[0], genero: D.periodos[0], clase: D.periodos[0] };
    let varGrupo = Object.keys(D.grupos)[0];
    const dibGrupos = () => {
      G.barras($("g-grupos"), D.grupos[varGrupo][per.quienes], { izq: 220, max: 45 });
      G.barras($("g-tamano"), D.tamano[per.quienes], { max: 45 });
    };
    botones("p-quienes", D.periodos.map((p) => [p, p]), (p) => { per.quienes = p; dibGrupos(); });
    botones("b-grupos", Object.keys(D.grupos).map((k) => [k, k.replace(" (ISCO 1 dígito)", "")]),
      (k) => { varGrupo = k; dibGrupos(); });
    // Perfil del afiliado
    tabla("t-perfil", ["Rasgo", "Afiliados 2002-2010", "Afiliados 2014-2018", "Afiliados 2020-2023", "Todos los asalariados 2020-2023"],
      D.perfil_retrato.map((r) => {
        const u = r.rasgo.startsWith("Edad") ? "" : " %";
        const f = (v) => (v == null ? "—" : fmt(v) + u);
        return [r.rasgo, f(r.a1), f(r.a2), `<b>${f(r.a3)}</b>`, f(r.s3)];
      }));
    botones("b-perfil", Object.keys(D.perfil).map((k) => [k, k]), (k) => {
      const izq = k.startsWith("Clase") ? 290 : 140;
      G.grupos($("g-perfil"), D.perfil[k].periodos, { izq, max: 100, paso: 20 });
      G.grupos($("g-perfil-frente"), D.perfil[k].frente, { izq, max: 100, paso: 20, colores: [2, 0] });
    });
    G.lineas($("g-perfil-rondas"), D.perfil_rondas, { cortes: [2012], ymax: 70, paso: 10,
      xticks: [2002, 2006, 2010, 2014, 2018, 2023], etiqueta: "Mujeres, mayores de 50 y trabajo de producción entre los afiliados" });
    // 4. Género y edad
    G.lineas($("g-sexo-ronda"), D.sexo_ronda.slice().reverse(), { cortes: [2012], ymax: 30, colores: [1, 0],
      xticks: [2002, 2006, 2010, 2014, 2018, 2023], etiqueta: "Afiliación por sexo" });
    G.lineas($("g-mujeres"), D.mujeres, { cortes: [2012], ymin: 20, ymax: 60, colores: [1, 0], sinBanda: true,
      xticks: [2002, 2006, 2010, 2014, 2018, 2023], nTxt: "afiliados en la muestra" });
    const sexoCol = { colores: [0, 1] };
    const recorta = (d, n) => ({ categorias: d.categorias.slice(0, n), series: d.series.map((s) => ({ nombre: s.nombre, valores: s.valores.slice(0, n) })) });
    const dibGenero = () => {
      const p = per.genero;
      G.grupos($("g-sexo-edad"), D.sexo_edad[p], Object.assign({ izq: 110, max: 35 }, sexoCol));
      G.grupos($("g-sexo-sector"), recorta(D.sexo_sector[p], 2), Object.assign({ izq: 80, max: 45 }, sexoCol));
      G.grupos($("g-sexo-contrato"), D.sexo_contrato[p], Object.assign({ izq: 110, max: 35 }, sexoCol));
      G.grupos($("g-sexo-clase"), D.sexo_clase[p], Object.assign({ izq: 290, max: 35 }, sexoCol));
      G.grupos($("g-edad-contrato"), { categorias: D.edad_contrato[p].categorias.slice(0, 2),
        series: D.edad_contrato[p].series.map((s) => ({ nombre: s.nombre + " años", valores: s.valores.slice(0, 2) })) },
        { izq: 110, max: 40 });
    };
    botones("p-genero", D.periodos.map((p) => [p, p]), (p) => { per.genero = p; dibGenero(); });
    const ba = D.brechas_ajustadas.filter((d) => ["sexo", "grupo_edad", "contrato", "jornada"].includes(d.variable));
    const nomVar = { sexo: "", grupo_edad: "", contrato: "Contrato ", jornada: "Jornada " };
    const etq = (d) => (d.variable === "grupo_edad" ? d.l + " años" : d.variable === "sexo" ? d.l : nomVar[d.variable] + d.l.toLowerCase());
    G.grupos($("g-ajustadas"), { categorias: ba.map(etq), series: [
      { nombre: "Tasa observada", valores: ba.map((d) => ({ l: etq(d), v: d.bruta, n: d.n })) },
      { nombre: "Ajustada (mismo empleo y estudios)", valores: ba.map((d) => ({ l: etq(d), v: d.ajustada, n: d.n })) }] },
      { izq: 170, max: 30, colores: [0, 2] });

    // 5. Generaciones
    G.lineas($("g-edad-media"), D.edad_media, { cortes: [2012], ymin: 30, ymax: 55, paso: 5, unidad: " años",
      xticks: [2002, 2006, 2010, 2014, 2018, 2023], sinBanda: true });
    // Solo las tres generaciones con suficientes rondas (las de antes de 1950 y de 1995 o después tienen 2-3 puntos)
    const coh = D.cohortes.filter((s) => ["1950-1964", "1965-1979", "1980-1994"].includes(s.nombre))
      .map((s) => ({ nombre: "Nacidos en " + s.nombre, puntos: s.puntos }));
    G.lineas($("g-cohortes"), coh, { sinBanda: true, etiquetas: false, xmin: 20, xmax: 62, ymax: 35,
      xticks: [20, 30, 40, 50, 60], xfmt: (v) => Math.round(v) + " años", nTxt: "n" });
    tabla("t-envejecimiento", ["Año", "Edad media", "% 50 años o más", "% mujeres", "% sector público", "% universitarios"],
      D.envejecimiento.map((r) => [r.anio, fmt(r.edad_af), fmt(r.pct50), fmt(r.pct_muj), r.pct_pub == null ? "—" : fmt(r.pct_pub), fmt(r.pct_univ)]));
    // 6. Clase y renta
    const dibClase = () => {
      const p = per.clase;
      G.barras($("g-clase-nivel"), D.clase_nivel[p], { izq: 290, max: 35, etiqueta: "Afiliación por nivel de cualificación" });
      G.barras($("g-clase-logica"), D.clase_logica[p], { izq: 150, max: 35 });
      G.barras($("g-deciles"), D.deciles[p], { izq: 80, max: 40, fila: 24 });
      G.barras($("g-percepcion"), D.percepcion[p], { izq: 110, max: 35 });
    };
    botones("p-clase", D.periodos.map((p) => [p, p]), (p) => { per.clase = p; dibClase(); });
    // 7. Modelo
    G.puntos($("g-modelo"), D.modelo.terminos.map((d) => Object.assign({}, d, { destacar: false,
      extra: `p = ${fmt(d.p, 3)}` })), { log: true, min: 0.1, max: 5, ref: 1, ticks: [0.1, 0.25, 0.5, 1, 2, 4],
      izq: 300, dec: 2, que: "Odds ratio", fila: 24 });
    $("n-modelo").textContent = `Regresión logística ponderada, ESS 2008-2023 (sin 2012), asalariados ocupados de 16 a 64 años, n = ${D.modelo.n.toLocaleString("es-ES")}. Incluye efectos fijos de ronda. Pseudo-R² de McFadden = ${fmt(D.modelo.r2, 3)}. Línea vertical en 1 = sin efecto. Escala logarítmica.`;
    // 8. Política
    const sitCol = { colores: [0, 1] };
    G.grupos($("g-voto-cis"), D.voto_cis_2023, Object.assign({ izq: 200, max: 50 }, sitCol));
    G.grupos($("g-voto-ess"), D.voto_ess_2023, Object.assign({ izq: 200, max: 50 }, sitCol));
    G.lineas($("g-participacion"), D.participacion_ess, { cortes: [2012], ymin: 50, ymax: 100, paso: 10,
      xticks: [2002, 2006, 2010, 2014, 2018, 2023] });
    const perAct = "2020-2023";
    const ac = D.actitudes.filter((a) => a.periodo === perAct);
    const nom = { Actual: "Afiliados", Antes: "Antiguos afiliados", Nunca: "Nunca afiliados" };
    tabla("t-actitudes", [`${perAct}`, "Izquierda (0) - derecha (10)", "Igualitarismo (1-5)", "Satisf. democracia", "Religiosidad", "% ingresos difíciles"],
      ac.map((a) => [nom[a.situacion], fmt(a.izq_der, 2), fmt(a.igualitarismo, 2), fmt(a.democracia, 2), fmt(a.religiosidad, 2), fmt(a.dificil)]));
    // 9. Participación y motivos (CIS)
    const etAct = ["Afiliados asalariados de 18 a 64 años", "Todos los afiliados de 18 años o más"];
    G.barras($("g-activos"), D.cis_activos.map((d, i) => Object.assign({}, d, { l: etAct[i] })),
      { izq: 280, max: 60, que: "Participan activamente" });
    const corto = (s) => s.replace("Porque de forma conjunta se pueden lograr más objetivos que individualmente", "Lograr más juntos que solo")
      .replace("Por defender sus intereses", "Defender sus intereses").replace("Por obligación profesional", "Obligación profesional")
      .replace("Por poner en práctica sus ideas, valores, principios", "Poner en práctica sus ideas").replace("Por informarse", "Informarse")
      .replace("Porque considera que la implicación personal o ciudadana es necesaria", "La implicación es necesaria")
      .replace("Por circunstancias personales (edad, enfermedad, cambio de residencia, etc.)", "Circunstancias personales")
      .replace("Por motivos profesionales (le relevaron de sus funciones, cambió de empleo, etc.)", "Motivos profesionales o de empleo")
      .replace("Porque no servía para nada", "No servía para nada")
      .replace("Porque surgieron discrepancias con otros miembros de la organización o asociación", "Discrepancias internas")
      .replace("Por falta de tiempo", "Falta de tiempo")
      .replace("Porque la causa o tema que defendía dejó de ser importante para Ud.", "La causa dejó de importarle")
      .replace("Por extinción de la asociación o grupo (cierre de empresa, finalización de estudios, etc.)", "Cierre de la empresa u organización");
    G.barras($("g-motivos"), D.cis_motivos.slice(0, 7).map((d) => Object.assign({}, d, { l: corto(d.l) })),
      { izq: 240, max: 45, que: "% de afiliados" });
    G.barras($("g-abandono"), D.cis_abandono.slice(0, 7).map((d) => Object.assign({}, d, { l: corto(d.l) })),
      { izq: 240, max: 45, que: "% de antiguos afiliados" });
    G.barras($("g-clase-subjetiva"), D.cis_clase_subjetiva, { izq: 160, max: 55 });
    // 10. Europa
    const [med, esp] = D.eu_evolucion;
    G.lineas($("g-eu-evolucion"), [Object.assign({}, med), Object.assign({}, esp)], { cortes: [2012], ymax: 50, colores: [0, 1],
      bandaTxt: "Percentiles 25-75", nTxt: "países", xticks: [2002, 2006, 2010, 2014, 2018, 2023] });
    G.puntos($("g-eu-ranking"), D.eu_ranking.map((d) => Object.assign({}, d, { destacar: d.c === "ES" })),
      { min: 0, max: 100, paso: 10, unidad: " %", que: "Afiliados", izq: 130 });
    const nomBr = { brecha_mujeres_hombres: "Mujeres − hombres", brecha_jovenes_mayores: "16-34 − 50-64 años",
      brecha_publico_privado: "Público − privado", brecha_temporal_indefinido: "Temporal − indefinido",
      brecha_noculificados_serviciosalto: "No cualificados − directivos y profesionales" };
    botones("b-brechas", Object.entries(nomBr), (k) => {
      const ds = D.eu_brechas[k].slice().sort((a, b) => b.v - a.v)
        .map((d) => ({ l: d.l, v: d.v, destacar: d.c === "ES", w: d.nmin < 100, n: null, extra: `Grupo más pequeño: ${d.nmin} casos` }));
      G.puntos($("g-eu-brechas"), ds, { signo: true, unidad: " p.", que: nomBr[k], izq: 130, ref: 0, paso: 10 });
    });
    // 11. Comunitat Valenciana
    G.grupos($("g-cv"), D.cv_comparacion, { izq: 230, max: 40, colores: [0, 1] });
    G.barras($("g-cv-grupos"), D.cv_grupos.filter((d) => !/Otro|Sin contrato/.test(d.l)), { izq: 230, max: 55 });
    // 12. Tipología
    const clases = ["Clase trabajadora tradicional", "Clase intermedia", "Clase media funcionarial", "Clase baja de servicios",
      "Precariado", "Clase baja de servicios y precariado"];
    const per1 = "R1-R10 (2002-2020)", per2 = "R1-R11 (2002-2023)";
    const ref = { "Clase trabajadora tradicional": 51, "Clase media funcionarial": 27, "Clase baja de servicios": 20, Precariado: 3 };
    const val = (p, c) => { const r = D.tipologia.find((t) => t.periodo === p && t.clase === c); return r ? fmt(r.pct) + " %" : "—"; };
    tabla("t-tipologia", ["Clase", "Martín Artiles (2023)", "Réplica 2002-2020", "Actualización 2002-2023"],
      clases.map((c) => [c, ref[c] != null ? ref[c] + " %" : "—", val(per1, c), val(per2, c)]));
  }

  dibujar();
  window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", dibujar);
  // Redibujar al cambiar de ancho (los botones conservan la opción por defecto)
  let ancho = window.innerWidth, espera;
  window.addEventListener("resize", () => {
    clearTimeout(espera);
    espera = setTimeout(() => { if (Math.abs(window.innerWidth - ancho) > 40) { ancho = window.innerWidth; dibujar(); } }, 200);
  });
})();
