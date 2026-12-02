"""Pruebas de N18: contraste de los tokens, estimador JS = Python, revisor JS = Python, reglas de precio, ejemplos del revisor,
cifras de la cabecera iguales a los resultados reales de PP20, palabras prohibidas y datos privados."""
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

from blindada import estimador as EST
from blindada import revisor as REV

ROOT = Path(__file__).resolve().parent.parent
PP20 = ROOT.parent / "pp20-web-blindada"


def _lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


PARES = {"texto": ("#1f1712", "#f6f1e7"), "texto tarjeta": ("#1f1712", "#fffdf8"), "apagado": ("#5a4a3f", "#f6f1e7"), "apagado tarjeta": ("#5a4a3f", "#fffdf8"),
         "enlace": ("#8a1c2b", "#f6f1e7"), "enlace tarjeta": ("#8a1c2b", "#fffdf8"), "peligro": ("#a3201a", "#fffdf8"), "ok": ("#1f6b3a", "#fffdf8"),
         "héroe": ("#f8efe4", "#2a0f14"), "héroe apagado": ("#e0cbbd", "#2a0f14"), "latón en héroe": ("#e2b65c", "#2a0f14"),
         "celda valor": ("#e2b65c", "#3a161c"), "celda texto": ("#f8efe4", "#3a161c"), "celda fuente": ("#e0cbbd", "#3a161c"), "botón": ("#2a0f14", "#e2b65c"),
         "oscuro texto": ("#f3ebe4", "#141011"), "oscuro tarjeta": ("#f3ebe4", "#1d1718"), "oscuro apagado": ("#cdbdb3", "#1d1718"), "oscuro apagado fondo": ("#cdbdb3", "#141011"),
         "oscuro enlace": ("#f0a3ad", "#141011"), "oscuro enlace tarjeta": ("#f0a3ad", "#1d1718"), "oscuro peligro": ("#ff9e96", "#1d1718"), "oscuro ok": ("#7fd69a", "#1d1718"),
         "oscuro héroe": ("#f8efe4", "#1a0a0d"), "oscuro héroe apagado": ("#e0cbbd", "#1a0a0d"), "oscuro latón": ("#e2b65c", "#1a0a0d")}
PROHIBIDAS = re.compile(r"\b(certificad[oa]s?|garantizad[oa]s?|certified|guaranteed)\b", re.I)
PRIVADOS = ("luisfeliz073", "lopezyjeremy321@gmail")


def node():
    return shutil.which("node")


def correr_js(script):
    return json.loads(subprocess.run([node(), "-e", script], capture_output=True, text=True, check=True, encoding="utf-8").stdout)


class Contraste(unittest.TestCase):
    def test_tokens(self):
        malos = {k: round(ratio(a, b), 2) for k, (a, b) in PARES.items() if ratio(a, b) < 4.5}
        self.assertFalse(malos, malos)

    def test_pares_existen_en_css(self):
        css = (ROOT / "web" / "site.css").read_text(encoding="utf-8").lower()
        for k, (a, b) in PARES.items():
            self.assertIn(a, css, k)
            self.assertIn(b, css, k)


class Estimador(unittest.TestCase):
    CASOS = [("abogado", 3, 1, "nuevo", False, True), ("contratista", 3, 1, "nuevo", False, False), ("abogado", 5, 2, "hasta10", True, True),
             ("abogado", 10, 4, "mas10", True, True), ("contratista", 6, 3, "mas10", True, False), ("otro", 0, 0, "raro", False, True),
             ("abogado", 1, 1, "nuevo", False, False), ("contratista", 12, 9, "hasta10", True, True), ("abogado", 4, 3, "nuevo", False, True)]

    def test_js_igual_que_python(self):
        if not node():
            self.skipTest("node no instalado")
        c = {k: getattr(EST, k) for k in ("BASE", "PAGINAS_INCLUIDAS", "PAGINA_EXTRA", "ESTADO_EXTRA", "CONTENIDO", "GBP", "TOPE", "MENSUAL", "DIAS_BASE", "DIAS_REVISION_ABOGADO", "DIAS_CONTENIDO")}
        js = (f"const E=require({json.dumps(str(ROOT / 'web' / 'estimador.js'))});const c={json.dumps(c)};"
              f"console.log(JSON.stringify({json.dumps(self.CASOS)}.map(a=>E.estimar(c,...a))))")
        self.assertEqual(correr_js(js), [EST.estimar(*x) for x in self.CASOS])

    def test_reglas(self):
        self.assertEqual(EST.estimar(), {"montaje": 750, "a_medida": False, "dias": 13, "mensual": 149, "primer_anio": 750 + 12 * 149})
        self.assertEqual(EST.estimar("contratista", plan=False)["montaje"], 600)
        self.assertEqual(EST.estimar("contratista", estados=4)["montaje"], 600)          # los estados no cuentan para contratistas
        self.assertEqual(EST.estimar(paginas=5)["montaje"], 750 + 2 * 60)
        self.assertTrue(EST.estimar(paginas=10, estados=4, contenido="mas10", gbp=True)["a_medida"])

    def test_rango_de_la_lista(self):
        """Lo mínimo coincide con los US$600 de la lista auditada y el tope con los US$1.200."""
        self.assertEqual(min(EST.BASE.values()), 600)
        self.assertEqual(EST.TOPE, 1200)
        self.assertEqual(EST.MENSUAL, 149)


class Revisor(unittest.TestCase):
    TEXTOS = [REV.EJEMPLOS[k][l] for k in ("malo", "bueno") for l in ("en", "es")] + [
        "", "We do not guarantee results. Attorney advertising.", "Nunca garantizamos nada; publicidad de abogados.", "Number one! #1 firm. Top-rated.",
        "Expertas en familia. Especializados en asilo.", "Won $1,200,000 in settlements and verdicts.", "No somos notarios.", "The best, the BEST.\nWe will win.",
        "Prior results do not guarantee a similar outcome. Responsible attorney: X. Attorney advertising. No attorney-client relationship is created.",
        "Garantía de 100 % en su caso. Ganaremos."]

    def test_js_igual_que_python(self):
        if not node():
            self.skipTest("node no instalado")
        c = {k: getattr(REV, k) for k in ("REGLAS", "REQUERIDOS", "RESULTADOS_PREVIOS", "NEGACION", "VENTANA")}
        js = (f"const R=require({json.dumps(str(ROOT / 'web' / 'revisor.js'))});const c={json.dumps(c)};"
              f"console.log(JSON.stringify({json.dumps(self.TEXTOS)}.map(t=>R.revisar(c,t))))")
        self.assertEqual(correr_js(js), [REV.revisar(t) for t in self.TEXTOS])

    def test_ejemplos(self):
        for l in ("en", "es"):
            malo, bueno = REV.revisar(REV.EJEMPLOS["malo"][l]), REV.revisar(REV.EJEMPLOS["bueno"][l])
            self.assertTrue(bueno["ok"], (l, bueno))
            self.assertEqual({h["regla"] for h in malo["hallazgos"]}, {r["id"] for r in REV.REGLAS}, l)
            self.assertEqual(set(malo["faltan"]), {"publicidad", "responsable", "sin_relacion", "resultados_previos"}, l)

    def test_negacion(self):
        self.assertEqual(REV.revisar("We do not guarantee results.")["hallazgos"], [])
        self.assertEqual(REV.revisar("Los resultados anteriores no garantizan nada.")["hallazgos"], [])
        self.assertEqual([h["regla"] for h in REV.revisar("No fee. We guarantee it.")["hallazgos"]], ["promesa"])   # la negación no cruza el punto


class CabeceraPP20(unittest.TestCase):
    def test_copia_igual_que_pp20(self):
        res = PP20 / "verificacion" / "resultados.json"
        if not res.exists():
            self.skipTest("pp20 no está al lado")
        d = json.loads(res.read_text(encoding="utf-8"))
        m = json.loads((ROOT / "datos" / "pp20-medidas.json").read_text(encoding="utf-8"))
        self.assertEqual(m["axe_violaciones"], d["axe"]["violations"])
        self.assertEqual(m["axe_paginas_x_temas"], d["axe"]["pages_x_themes"])
        self.assertEqual(m["consentimiento"], [d["consent"]["passed"], d["consent"]["total"]])
        self.assertEqual(m["publicidad_abogados"], d["summary"]["ads_rules"])
        self.assertEqual(m["api_formulario"], [d["intake_api_tests"]["passed"], d["intake_api_tests"]["total"]])

    def test_pagina_muestra_la_copia(self):
        pagina = ROOT / "site" / "es" / "web-blindada" / "index.html"
        if not pagina.exists():
            self.skipTest("falta construir site/")
        m = json.loads((ROOT / "datos" / "pp20-medidas.json").read_text(encoding="utf-8"))
        h = pagina.read_text(encoding="utf-8")
        self.assertIn(f'{m["consentimiento"][0]}/{m["consentimiento"][1]}', h)
        self.assertIn(m["publicidad_abogados"], h)
        self.assertIn(" · ".join(str(x) for x in m["lighthouse_servicio"]), h)


class Textos(unittest.TestCase):
    def archivos(self):
        for base in ("negocio", "web", "scripts", "blindada", "docs", "site"):
            for p in (ROOT / base).rglob("*"):
                if p.suffix in (".md", ".csv", ".py", ".js", ".html", ".css", ".json"):
                    yield p
        yield from (ROOT / x for x in ("README.md", "README.en.md", "AGENTS.md", "DECISIONES.md", "PENDIENTES.md") if (ROOT / x).exists())

    def test_sin_palabras_prohibidas(self):
        malos = [(p.name, m.group(0)) for p in self.archivos() for m in PROHIBIDAS.finditer(p.read_text(encoding="utf-8"))]
        self.assertFalse(malos, malos)

    def test_sin_correos_privados(self):
        for p in self.archivos():
            t = p.read_text(encoding="utf-8").lower()
            for x in PRIVADOS:
                self.assertNotIn(x, t, p.name)


if __name__ == "__main__":
    unittest.main()
