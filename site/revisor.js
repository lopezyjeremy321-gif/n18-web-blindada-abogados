// Revisor de textos de publicidad de abogados. Misma lógica que blindada/revisor.py; las reglas vienen del JSON de la página.
// Todo ocurre en el navegador: el texto no sale del equipo. No es asesoría legal.
"use strict";
const N18R = {
  negado(c, t, inicio) {
    let prefijo = t.slice(Math.max(0, inicio - c.VENTANA), inicio);
    for (const sep of ".!?\n") {
      const i = prefijo.lastIndexOf(sep);
      if (i >= 0) prefijo = prefijo.slice(i + 1);
    }
    return new RegExp(c.NEGACION).test(prefijo);
  },
  revisar(c, texto) {
    const t = String(texto || "").toLowerCase();
    const hallazgos = [];
    for (const r of c.REGLAS) {
      for (const p of r.patrones) {
        for (const m of t.matchAll(new RegExp(p, "g"))) {
          if (m[0] && !(r.negable && N18R.negado(c, t, m.index))) hallazgos.push({ regla: r.id, texto: m[0] });
        }
      }
    }
    const requeridos = c.REQUERIDOS.concat(hallazgos.some((h) => h.regla === "resultado") ? [c.RESULTADOS_PREVIOS] : []);
    const faltan = requeridos.filter((q) => !q.cualquiera.some((x) => t.includes(x))).map((q) => q.id);
    return { hallazgos, faltan, ok: hallazgos.length === 0 && faltan.length === 0 };
  },
};
if (typeof module !== "undefined") module.exports = N18R;

if (typeof document !== "undefined") {
  const f = document.getElementById("revisor");
  if (f) {
    const c = JSON.parse(document.getElementById("datos-revisor").textContent);
    const lang = document.documentElement.lang === "es" ? "es" : "en";
    const area = document.getElementById("r-texto");
    const out = document.getElementById("r-salida");
    const reglas = Object.fromEntries(c.REGLAS.map((r) => [r.id, r]));
    const req = Object.fromEntries(c.REQUERIDOS.concat([c.RESULTADOS_PREVIOS]).map((q) => [q.id, q]));
    const li = (txt, cls) => {
      const el = document.createElement("li");
      el.className = cls;
      el.textContent = txt;
      return el;
    };
    const pintar = () => {
      const r = N18R.revisar(c, area.value);
      out.replaceChildren();
      const h = document.createElement("p");
      h.className = r.ok ? "r-ok" : "r-mal";
      h.id = "r-resumen";
      h.textContent = r.ok ? c.textos.ok : c.textos.resumen.replace("{h}", r.hallazgos.length).replace("{f}", r.faltan.length);
      out.append(h);
      if (r.hallazgos.length) {
        const ul = document.createElement("ul");
        ul.className = "r-lista";
        ul.id = "r-hallazgos";
        r.hallazgos.forEach((x) => ul.append(li(`«${x.texto}» · ${reglas[x.regla][lang]}`, "r-h")));
        out.append(ul);
      }
      if (r.faltan.length) {
        const t2 = document.createElement("p");
        t2.className = "r-sub";
        t2.textContent = c.textos.faltan;
        const ul = document.createElement("ul");
        ul.className = "r-lista";
        ul.id = "r-faltan";
        r.faltan.forEach((id) => ul.append(li(req[id][lang], "r-f")));
        out.append(t2, ul);
      }
    };
    f.addEventListener("submit", (ev) => {
      ev.preventDefault();
      pintar();
    });
    document.querySelectorAll("[data-ejemplo]").forEach((b) =>
      b.addEventListener("click", () => {
        area.value = c.EJEMPLOS[b.dataset.ejemplo][lang];
        pintar();
      })
    );
  }
}
