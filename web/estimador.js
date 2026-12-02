// Estimador de montaje + plan de cuidado. Misma lógica que blindada/estimador.py (los tests comparan ambas con node).
// No se envía nada a ningún servidor: el botón abre un correo con las respuestas.
"use strict";
const N18E = {
  estimar(c, sector, paginas, estados, contenido, gbp, plan) {
    const s = Object.prototype.hasOwnProperty.call(c.BASE, sector) ? sector : "abogado";
    const p = Math.max(1, Math.min(10, Math.trunc(Number(paginas) || 1)));
    const e = s === "abogado" ? Math.max(1, Math.min(4, Math.trunc(Number(estados) || 1))) : 1;
    const k = Object.prototype.hasOwnProperty.call(c.CONTENIDO, contenido) ? contenido : "nuevo";
    const extraP = Math.max(0, p - c.PAGINAS_INCLUIDAS);
    const montaje = c.BASE[s] + c.PAGINA_EXTRA * extraP + c.ESTADO_EXTRA * (e - 1) + c.CONTENIDO[k] + (gbp ? c.GBP : 0);
    const dias = c.DIAS_BASE + (s === "abogado" ? c.DIAS_REVISION_ABOGADO : 0) + extraP + 2 * (e - 1) + c.DIAS_CONTENIDO[k] + (gbp ? 1 : 0);
    const mensual = plan ? c.MENSUAL : 0;
    return { montaje, a_medida: montaje > c.TOPE, dias, mensual, primer_anio: montaje + 12 * mensual };
  },
};
if (typeof module !== "undefined") module.exports = N18E;

if (typeof document !== "undefined") {
  const f = document.getElementById("estimador");
  if (f) {
    const c = JSON.parse(document.getElementById("datos-estimador").textContent);
    const lang = document.documentElement.lang === "es" ? "es" : "en";
    const fmt = (x) => "US$" + x.toLocaleString(lang === "es" ? "es-ES" : "en-US", { useGrouping: "always" });
    const filaEstados = document.getElementById("fila-estados");
    const leer = () => {
      const d = new FormData(f);
      return N18E.estimar(c, d.get("sector"), d.get("paginas"), d.get("estados"), d.get("contenido"), d.get("gbp") === "si", d.get("plan") === "si");
    };
    const pintar = () => {
      const r = leer();
      filaEstados.hidden = new FormData(f).get("sector") !== "abogado";
      document.getElementById("e-montaje").textContent = fmt(r.montaje);
      document.getElementById("e-nota").textContent = r.a_medida ? c.textos.a_medida : c.textos.en_rango;
      document.getElementById("e-dias").textContent = c.textos.dias.replace("{d}", r.dias);
      document.getElementById("e-mensual").textContent = r.mensual ? fmt(r.mensual) + c.textos.mes : c.textos.sin_plan;
      document.getElementById("e-anio").textContent = fmt(r.primer_anio);
    };
    f.addEventListener("input", pintar);
    f.addEventListener("change", pintar);
    pintar();
    f.addEventListener("submit", (ev) => {
      ev.preventDefault();
      const r = leer();
      const lineas = [...f.querySelectorAll("[data-etiqueta]")]
        .filter((el) => !el.closest("[hidden]"))
        .map((el) => `${el.dataset.etiqueta}: ${el.tagName === "SELECT" ? el.selectedOptions[0].textContent : el.value || "—"}`);
      lineas.push(`${c.textos.resumen}: ${fmt(r.montaje)} · ${c.textos.dias.replace("{d}", r.dias)} · ${r.mensual ? fmt(r.mensual) + c.textos.mes : c.textos.sin_plan}`);
      const asunto = encodeURIComponent(c.textos.asunto);
      window.location.href = `mailto:jeremy@jeiperdservices.com?subject=${asunto}&body=${encodeURIComponent(lineas.join("\n"))}`;
    });
  }
}
