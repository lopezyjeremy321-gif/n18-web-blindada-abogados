"""Verificación de N18: axe (WCAG 2.2 AA + buenas prácticas) en EN y ES, claro y oscuro; móvil 390 px sin scroll horizontal;
el estimador usado de verdad (se cambian respuestas y se comparan montaje, plazo, plan y primer año con Python); el revisor de
textos usado de verdad (ejemplo con riesgos, ejemplo correcto y un texto escrito a mano, comparados con Python); la ficha de la
cabecera con las 6 mediciones de PP20; documentos servidos; HTML compatible con la CSP (sin estilos ni scripts en línea).
Puerto 4690 (rango de N18: 4690–4699). Salida: verificacion/sitio.json y verificacion/resultados.json"""
import functools
import json
import re
import subprocess
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from blindada.estimador import estimar  # noqa: E402
from blindada.revisor import EJEMPLOS, revisar  # noqa: E402

TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]
PAGINAS = ("/shielded-websites/", "/es/web-blindada/", "/", "/es/")
PUERTO = 4690
TEXTO_MANO = "Somos especialistas en accidentes. Ganaremos su caso. Publicidad de abogados."


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def guess_type(self, path):
        return "text/javascript" if str(path).endswith(".js") else super().guess_type(path)


def num(s):
    return int(re.sub(r"\D", "", s) or 0)


def main():
    s = ThreadingHTTPServer(("127.0.0.1", PUERTO), functools.partial(Q, directory=str(ROOT / "site")))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{PUERTO}"
    out = {"axe": {}}
    axe = Axe()
    shots = ROOT / "docs" / "capturas"
    shots.mkdir(parents=True, exist_ok=True)
    errores = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for scheme in ("light", "dark"):
            ctx = b.new_context(color_scheme=scheme, viewport={"width": 1280, "height": 900})
            pg = ctx.new_page()
            for path in PAGINAS:
                pg.goto(base + path)
                pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
                pg.click('[data-ejemplo="malo"]')     # el revisor con resultados también pasa por axe
                v = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                out["axe"][f"{path} {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
            pg.goto(base + PAGINAS[1])
            pg.screenshot(path=str(shots / f"pagina-{'oscuro' if scheme == 'dark' else 'claro'}.png"), full_page=(scheme == "light"))
            if scheme == "light":
                pg.screenshot(path=str(ROOT / "web" / "og.png"), clip={"x": 0, "y": 0, "width": 1200, "height": 630})
            ctx.close()

        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errores.append(str(e)))
        pg.on("console", lambda m: errores.append(m.text) if m.type == "error" else None)
        pg.goto(base + PAGINAS[1])
        leer = lambda: {k: pg.inner_text(f"#e-{k}") for k in ("montaje", "dias", "mensual", "anio")}
        inicial = leer()
        pg.select_option("#f-sector", "contratista")
        estados_oculto = pg.locator("#fila-estados").is_hidden()
        pg.select_option("#f-sector", "abogado")
        pg.fill("#f-paginas", "5")
        pg.fill("#f-estados", "2")
        pg.select_option("#f-contenido", "hasta10")
        pg.select_option("#f-gbp", "si")
        final = leer()
        nota = pg.inner_text("#e-nota")
        esperado = estimar("abogado", 5, 2, "hasta10", True, True)
        pg.locator("#estimador-h").scroll_into_view_if_needed()
        pg.screenshot(path=str(shots / "estimador.png"))

        revisor = {}
        for k in ("malo", "bueno"):
            pg.click(f'[data-ejemplo="{k}"]')
            py = revisar(EJEMPLOS[k]["es"])
            revisor[k] = {"pagina": {"hallazgos": pg.locator("#r-hallazgos li").count(), "faltan": pg.locator("#r-faltan li").count(), "ok": pg.locator(".r-ok").count() == 1,
                                     "resumen": pg.inner_text("#r-resumen")},
                          "python": {"hallazgos": len(py["hallazgos"]), "faltan": len(py["faltan"]), "ok": py["ok"]}}
            if k == "malo":
                pg.locator("#h-rev").scroll_into_view_if_needed()
                pg.screenshot(path=str(shots / "revisor.png"))
        pg.fill("#r-texto", TEXTO_MANO)
        pg.click("#revisor button[type=submit]")
        py = revisar(TEXTO_MANO)
        revisor["a_mano"] = {"texto": TEXTO_MANO, "pagina": {"hallazgos": pg.locator("#r-hallazgos li").count(), "faltan": pg.locator("#r-faltan li").count()},
                             "python": {"hallazgos": len(py["hallazgos"]), "faltan": len(py["faltan"]), "reglas": [h["regla"] for h in py["hallazgos"]]}}

        snap = json.loads((ROOT / "datos" / "pp20-medidas.json").read_text(encoding="utf-8"))
        ficha = {pg.locator(".ficha li").nth(i).get_attribute("data-medida"): pg.locator(".ficha li .valor").nth(i).inner_text() for i in range(pg.locator(".ficha li").count())}
        ld = json.loads(pg.locator('script[type="application/ld+json"]:not(#seo-faq)').first.text_content())
        archivos = {}
        for f in ("/docs/REGLAS-PUBLICIDAD-ABOGADOS.md", "/docs/plantillas/AVISOS-ABOGADOS.md", "/docs/plantillas/TEXTOS-CONTRATISTA.md", "/docs/CONTRATO.md", "/docs/CUESTIONARIO.md"):
            r = pg.request.get(base + f)
            archivos[f] = r.status == 200 and len(r.body()) > 300
        enlaces = {"pp20": pg.locator('a[href^="https://pp20-web-blindada.vercel.app"]').count(), "n09": pg.locator('a[href^="https://n09-plan-cuidado-web.vercel.app"]').count()}
        ctx.close()

        m = b.new_context(viewport={"width": 390, "height": 844}, color_scheme="dark")
        pg = m.new_page()
        for path in PAGINAS:
            pg.goto(base + path)
            out[f"movil_sin_scroll_horizontal {path}"] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        pg.goto(base + PAGINAS[1])
        pg.screenshot(path=str(shots / "movil-oscuro.png"))
        b.close()
    s.shutdown()

    inline = []
    for h in (ROOT / "site").rglob("*.html"):
        t = h.read_text(encoding="utf-8")
        if re.search(r"\sstyle=", t) or "<style" in t:
            inline.append(f"{h.name}: style")
        for tag in re.findall(r"<script[^>]*>", t):
            if "src=" not in tag and "application/json" not in tag and "application/ld+json" not in tag:
                inline.append(f"{h.relative_to(ROOT)}: {tag}")

    out.update({"estimador": {"inicial": inicial, "final": final, "nota": nota, "esperado": esperado, "estados_oculto_contratista": estados_oculto},
                "revisor": revisor, "ficha": ficha, "jsonld": ld, "archivos": archivos, "enlaces": enlaces, "csp_inline": inline, "errores_js": errores})
    out["axe_total"] = sum(sum(x["n"] for x in v) for v in out["axe"].values())
    (ROOT / "verificacion" / "sitio.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    pruebas = subprocess.run([sys.executable, "-X", "utf8", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"], cwd=ROOT, capture_output=True, text=True)
    n = re.search(r"Ran (\d+) tests", pruebas.stderr)
    lh = " / ".join(str(x) for x in snap["lighthouse_servicio"])
    res = {"fecha": "2026-12-02",
           "estimador_caso": {"pedido": "despacho, 5 páginas, 2 estados, hasta 10 páginas de contenido, perfil de Google, con plan", "pagina": final, "python": esperado},
           "revisor": revisor, "ficha_pp20": ficha, "axe_violaciones_total": out["axe_total"], "paginas_x_modos": len(out["axe"]), "errores_js": len(errores),
           "movil_sin_scroll_horizontal": all(v for k, v in out.items() if k.startswith("movil_")),
           "pruebas": {"ejecutadas": int(n.group(1)) if n else 0, "ok": pruebas.returncode == 0, "saltadas": pruebas.stderr.count("skipped")}}
    res["criterios"] = {
        "estimador_igual_que_python": num(final["montaje"]) == esperado["montaje"] and str(esperado["dias"]) in final["dias"] and num(final["mensual"]) == esperado["mensual"] and num(final["anio"]) == esperado["primer_anio"],
        "estimador_empieza_en_750_y_149": num(inicial["montaje"]) == 750 and num(inicial["mensual"]) == 149,
        "estimador_oculta_estados_a_contratistas": estados_oculto,
        "revisor_igual_que_python": all(revisor[k]["pagina"][x] == revisor[k]["python"][x] for k in revisor for x in ("hallazgos", "faltan")),
        "revisor_ejemplo_correcto_ok": revisor["bueno"]["pagina"]["ok"] and revisor["bueno"]["python"]["ok"],
        "ficha_6_mediciones_de_pp20": len(ficha) == 6 and ficha.get("ads") == snap["publicidad_abogados"] and ficha.get("lh") == lh and ficha.get("axe") == str(snap["axe_violaciones"]),
        "enlaza_pp20_y_n09": enlaces["pp20"] >= 3 and enlaces["n09"] >= 1,
        "jsonld_service_con_precios": ld.get("@type") == "Service" and len(ld.get("offers", [])) == 2,
        "documentos_servidos": all(archivos.values()), "html_sin_inline_para_csp": not inline,
        "axe_0": out["axe_total"] == 0, "movil_ok": res["movil_sin_scroll_horizontal"], "sin_errores_js": not errores, "pruebas_ok": res["pruebas"]["ok"],
    }
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps({k: v for k, v in out["axe"].items() if v}, ensure_ascii=False))


if __name__ == "__main__":
    main()
