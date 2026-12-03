"""Genera site/: /shielded-websites/ (EN, también en /) y /es/web-blindada/ (ES, también en /es/). Cabecera «ficha de
inspección» con las mediciones REALES de la prueba técnica PP20 (leídas de ../pp20-web-blindada/verificacion/resultados.json
y de sus informes de Lighthouse; se guarda una copia en datos/pp20-medidas.json para poder construir sin PP20 al lado),
estimador de montaje + plan, revisor de textos de publicidad de abogados, plan de cuidado y documentos.
Uso: python scripts/build_site.py"""
from __future__ import annotations

import html
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from blindada import estimador as EST  # noqa: E402
from blindada import revisor as REV  # noqa: E402

SITE = ROOT / "site"
PP20_DIR = ROOT.parent / "pp20-web-blindada"
SNAP = ROOT / "datos" / "pp20-medidas.json"
URL = "https://n18-web-blindada-abogados.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/n18-web-blindada-abogados"
PP20 = "https://pp20-web-blindada.vercel.app"
PP20_REPO = "https://github.com/lopezyjeremy321-gif/pp20-web-blindada"
N9 = "https://n09-plan-cuidado-web.vercel.app"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
E = html.escape
DOCS = [("REGLAS-PUBLICIDAD-ABOGADOS.md", "Bar advertising rules: what the templates do (not legal advice)", "Reglas de publicidad de abogados: qué hacen las plantillas (no es asesoría legal)"),
        ("plantillas/AVISOS-ABOGADOS.md", "Notice blocks for law offices (EN/ES)", "Bloques de avisos para despachos (EN/ES)"),
        ("plantillas/TEXTOS-CONTRATISTA.md", "Text blocks for contractors (EN/ES)", "Bloques de texto para contratistas (EN/ES)"),
        ("CONTRATO.md", "Contract (setup + care plan)", "Contrato (montaje + plan de cuidado)"), ("CUESTIONARIO.md", "Intake questionnaire", "Cuestionario de entrada")]


def medidas() -> dict:
    """Lee las cifras reales de PP20. Si PP20 no está al lado, usa la última copia guardada."""
    res = PP20_DIR / "verificacion" / "resultados.json"
    if not res.exists():
        return json.loads(SNAP.read_text(encoding="utf-8"))
    d = json.loads(res.read_text(encoding="utf-8"))
    lh = json.loads((PP20_DIR / "docs" / "lighthouse" / "mobile-servicio.json").read_text(encoding="utf-8"))
    gpc = d["consent"]["scenarios"]["gpc_accept"]
    m = {"axe_violaciones": d["axe"]["violations"], "axe_paginas_x_temas": d["axe"]["pages_x_themes"],
         "consentimiento": [d["consent"]["passed"], d["consent"]["total"]],
         "gpc_pixeles_publicidad": sum(1 for p in gpc["pixels"] if p == "ads"), "gpc_ad_storage": gpc["signals"]["ad_storage"],
         "publicidad_abogados": d["summary"]["ads_rules"], "api_formulario": [d["intake_api_tests"]["passed"], d["intake_api_tests"]["total"]],
         "foco_tapado": d["form_client_validation"]["focus_obscured_by_banner"],
         "lighthouse_servicio": [round(lh["categories"][k]["score"] * 100) for k in ("performance", "accessibility", "best-practices", "seo")],
         "lighthouse_fecha": lh["fetchTime"][:10]}
    SNAP.parent.mkdir(exist_ok=True)
    SNAP.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return m


T = {
    "en": {"path": "/shielded-websites/", "other": "/es/web-blindada/", "ol": "Español",
           "title": "Bilingual “shielded” websites for Hispanic law offices and contractors",
           "desc": "A bilingual EN/ES website that is accessible (WCAG 2.2 AA), respects privacy (Consent Mode v2 + GPC), captures leads with human-approved replies and, for law offices, follows the bar's advertising notices. US$600–1,200 setup + US$149/month care plan.",
           "skip": "Skip to content", "tag": "N18 · Shielded website", "exp": "File no. PP20 · measured, not promised",
           "h1": "A bilingual website your Spanish-speaking clients can use, and that won't get your firm in trouble.",
           "hero": "For immigration, injury and family law offices and for contractors who serve clients in Spanish in the US: accessible, private by default, with an intake form where a person approves every reply, and with the bar-advertising notices built into the template.",
           "cta": "Estimate your website", "cta2": "Book 15 minutes",
           "ficha_h": "Inspection sheet of the reference build (PP20)",
           "ficha": {"axe": ("accessibility violations (axe, WCAG 2.2 AA)", "{n} pages × light/dark"), "consent": ("consent scenarios passed", "undecided · accept · reject · GPC"),
                     "gpc": ("ad pixels fired with GPC on", "ad_storage = {s}"), "ads": ("bar-advertising checks (EN + ES)", "required notices present, banned claims absent"),
                     "api": ("intake form API tests", "validation, honeypot, rate limit, no promises in drafts"), "lh": ("Lighthouse mobile, service page", "performance · accessibility · best practices · SEO, {f}")},
           "sello": "Source: PP20 results file", "demo_ley": "Law office demo", "demo_techo": "Roofing demo",
           "quien_h": "Who it is for",
           "quien": [("Law offices", "Immigration, personal injury and family firms with Spanish-speaking clients. The template carries the responsible attorney, licensed states, “attorney advertising” and “no attorney-client relationship” notices, in both languages, and never uses “notario”.", "ceiba"),
                     ("Contractors", "Roofing, remodeling and HVAC companies. License number and insured status visible, quote request form in EN/ES, written warranty terms instead of vague promises.", "yaque")],
           "inc_h": "What every site includes",
           "est_h": "Estimate your website", "est_p": "A few questions, a price and a timeline. Nothing is sent: the button opens an email with your answers. Opening prices, to be confirmed in a 15-minute call.",
           "f": {"sector": "Type of business", "paginas": "Service or practice-area pages (each in EN + ES)", "estados": "States where the attorneys are licensed",
                 "contenido": "Existing content to rewrite or translate", "gbp": "Set up or tidy up the Google Business Profile too?", "plan": "Add the care plan?"},
           "contenido": {"nuevo": "None, we start fresh", "hasta10": "Up to 10 pages", "mas10": "More than 10 pages"}, "si": "Yes", "no": "No",
           "out": {"montaje": "Setup", "dias": "Timeline", "mensual": "Care plan", "anio": "First year"},
           "txt": {"dias": "{d} business days", "mes": "/month", "sin_plan": "Not included", "a_medida": "Above the US$1,200 package: I'll send a custom quote.",
                   "en_rango": "Within the US$600–1,200 package.", "resumen": "Estimate", "asunto": "Shielded website estimate"}, "est_btn": "Email me this estimate",
           "reg_h": "Bar advertising rules, built into the template",
           "reg_p": "Lawyer advertising in the US is governed by each state's rules of professional conduct (most follow ABA Model Rules 7.1–7.3; Texas and Florida have their own, stricter procedures). I don't give legal advice and I don't decide what your state allows: the responsible attorney reviews and approves every page. What I do is build the site so the usual requirements are hard to break:",
           "reg": [("No promised results", "No “we guarantee”, “we'll win” or “100%”. Case results only appear inside a component that always carries the “prior results” notice."),
                   ("Required notices", "“Attorney advertising”, responsible attorney, licensed states, office location and “contacting us does not create an attorney-client relationship” live in the footer and next to the form, in EN and ES."),
                   ("Words that need care", "No “expert” or “specialist” unless the state recognizes that specialization; no unverifiable comparisons (“the best”)."),
                   ("No “notario”", "Many Spanish speakers think a “notario” is a lawyer. In the US a notary public cannot give legal advice, so the site never uses the word and says it plainly."),
                   ("Same content in both languages", "The Spanish version can't promise more than the English one. A check compares both before publishing."),
                   ("A copy of every version", "Each published version is archived, because several states ask firms to keep their ads for a period.")],
           "rev_h": "Try it: review an advertising text", "rev_p": "Paste the text of a page or an ad. The reviewer flags risky phrases and missing notices so the attorney can look at them. It runs in your browser (nothing is sent) and it is not legal advice.",
           "rev_lbl": "Text to review (EN or ES)", "rev_btn": "Review text", "ej_malo": "Load a risky example", "ej_bueno": "Load a compliant example",
           "rtxt": {"ok": "No risky phrases and all the usual notices are present. The attorney still reviews it.", "resumen": "{h} phrases to review · {f} notices missing", "faltan": "Missing notices:"},
           "plan_h": "Care plan · US$149/month", "plan_p": "The site needs looking after: plugins, banners and texts change. This is the N9 care plan adapted to law offices and contractors.", "plan_l": "See the N9 care plan",
           "pasos_h": "How it works", "pasos": ["15-minute call and questionnaire: practice areas or services, states, existing content.", "Fixed quote within the package, 50% to start.",
                                                 "I build the EN/ES site on the reference template and run the checks (axe, consent, form, notices).", "The responsible attorney (or the owner) reviews and approves every text. Nothing is published without that approval.",
                                                 "Launch, a report with the measured results, and the care plan starts."],
           "no_h": "What I don't do", "no": ["Give legal advice or tell you what your state bar allows", "Write promised outcomes, fake reviews or testimonials", "Reply to leads automatically: a person approves every answer", "Promise rankings in Google or legal compliance"],
           "docs_h": "Templates and documents", "faq_h": "Questions",
           "faq": [("Why US$149/month?", "It's the N9 Plus care plan (US$129) plus what this kind of site needs every month: re-testing the consent banner with and without GPC, re-checking the advertising notices after each change, and a test submission of the form."),
                   ("Can I use my current domain and hosting?", "Yes. The reference build runs on Vercel, but the site is static HTML and works on most hosts; the form needs a small serverless function or your existing form provider."),
                   ("Do you use Google Analytics?", "Only if you want it, and it only loads in the modes the visitor accepts. By default everything is denied, and with GPC advertising stays denied."),
                   ("Who owns the site and the Google profile?", "You do. I work as an administrator, never as the owner, and you keep the code under your account.")],
           "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)"},
    "es": {"path": "/es/web-blindada/", "other": "/shielded-websites/", "ol": "English",
           "title": "Web bilingüe «blindada» para despachos de abogados y contratistas hispanos",
           "desc": "Una web bilingüe EN/ES accesible (WCAG 2.2 AA), que respeta la privacidad (Consent Mode v2 + GPC), capta clientes con respuestas aprobadas por una persona y, en despachos, sigue los avisos de publicidad del colegio de abogados. US$600–1.200 de montaje + plan de cuidado de US$149/mes.",
           "skip": "Saltar al contenido", "tag": "N18 · Web blindada", "exp": "Expediente PP20 · medido, no prometido",
           "h1": "Una web bilingüe que sus clientes hispanos pueden usar y que no le mete en problemas con el colegio de abogados.",
           "hero": "Para despachos de inmigración, lesiones y familia y para contratistas que atienden a clientes en español en EE. UU.: accesible, privada por defecto, con un formulario en el que una persona aprueba cada respuesta, y con los avisos de publicidad de abogados dentro de la plantilla.",
           "cta": "Calcule su web", "cta2": "Agenda 15 minutos",
           "ficha_h": "Ficha de inspección del montaje de referencia (PP20)",
           "ficha": {"axe": ("violaciones de accesibilidad (axe, WCAG 2.2 AA)", "{n} páginas × claro/oscuro"), "consent": ("escenarios de consentimiento superados", "sin decidir · aceptar · rechazar · GPC"),
                     "gpc": ("píxeles de publicidad con GPC activado", "ad_storage = {s}"), "ads": ("comprobaciones de publicidad de abogados (EN + ES)", "avisos requeridos presentes, promesas ausentes"),
                     "api": ("pruebas de la API del formulario", "validación, campo trampa, límite por IP, borradores sin promesas"), "lh": ("Lighthouse móvil, página del servicio", "rendimiento · accesibilidad · buenas prácticas · SEO, {f}")},
           "sello": "Fuente: resultados de PP20", "demo_ley": "Demo de despacho", "demo_techo": "Demo de techos",
           "quien_h": "Para quién es",
           "quien": [("Despachos de abogados", "Inmigración, lesiones personales y familia, con clientes que hablan español. La plantilla lleva el abogado responsable, los estados de licencia y los avisos de «publicidad de abogados» y «no crea una relación abogado-cliente» en los dos idiomas, y nunca usa «notario».", "ceiba"),
                     ("Contratistas", "Techos, remodelación y aire acondicionado. Número de licencia y seguro visibles, formulario de cotización EN/ES y condiciones de garantía por escrito en lugar de promesas vagas.", "yaque")],
           "inc_h": "Qué incluye cada web",
           "est_h": "Calcule su web", "est_p": "Unas pocas preguntas, un precio y un plazo. No se envía nada: el botón abre un correo con sus respuestas. Precios de apertura, a confirmar en una llamada de 15 minutos.",
           "f": {"sector": "Tipo de negocio", "paginas": "Páginas de servicio o de área de práctica (cada una en EN + ES)", "estados": "Estados donde tienen licencia los abogados",
                 "contenido": "Contenido existente que hay que reescribir o traducir", "gbp": "¿Configurar u ordenar también el perfil de Google?", "plan": "¿Añadir el plan de cuidado?"},
           "contenido": {"nuevo": "Ninguno, empezamos de cero", "hasta10": "Hasta 10 páginas", "mas10": "Más de 10 páginas"}, "si": "Sí", "no": "No",
           "out": {"montaje": "Montaje", "dias": "Plazo", "mensual": "Plan de cuidado", "anio": "Primer año"},
           "txt": {"dias": "{d} días hábiles", "mes": "/mes", "sin_plan": "No incluido", "a_medida": "Supera el paquete de US$1.200: le envío una cotización a medida.",
                   "en_rango": "Dentro del paquete de US$600–1.200.", "resumen": "Estimación", "asunto": "Estimación de web blindada"}, "est_btn": "Enviarme esta estimación",
           "reg_h": "Reglas de publicidad de abogados, dentro de la plantilla",
           "reg_p": "La publicidad de abogados en EE. UU. la regulan las reglas de conducta profesional de cada estado (la mayoría sigue las Model Rules 7.1–7.3 de la ABA; Texas y Florida tienen procedimientos propios y más estrictos). No doy asesoría legal ni decido qué permite su estado: el abogado responsable revisa y aprueba cada página. Lo que hago es construir la web para que los requisitos habituales sean difíciles de romper:",
           "reg": [("Sin prometer resultados", "Nada de «garantizamos», «ganaremos» ni «100 %». Los resultados de casos solo aparecen dentro de un bloque que siempre lleva el aviso de «resultados anteriores»."),
                   ("Avisos requeridos", "«Publicidad de abogados», abogado responsable, estados de licencia, ubicación de la oficina y «contactarnos no crea una relación abogado-cliente» van en el pie y junto al formulario, en ES y EN."),
                   ("Palabras con cuidado", "Nada de «experto» ni «especialista» salvo que el estado reconozca esa especialización; nada de comparaciones que no se pueden verificar («los mejores»)."),
                   ("Sin «notario»", "Muchos hispanohablantes creen que un «notario» es un abogado. En EE. UU. un notary public no puede dar asesoría legal, así que la web nunca usa la palabra y lo aclara."),
                   ("El mismo contenido en los dos idiomas", "La versión en español no puede prometer más que la inglesa. Una comprobación compara ambas antes de publicar."),
                   ("Copia de cada versión", "Se archiva cada versión publicada, porque varios estados piden conservar los anuncios durante un tiempo.")],
           "rev_h": "Pruébelo: revise un texto publicitario", "rev_p": "Pegue el texto de una página o de un anuncio. El revisor señala frases de riesgo y avisos que faltan para que el abogado los mire. Funciona en su navegador (no se envía nada) y no es asesoría legal.",
           "rev_lbl": "Texto a revisar (ES o EN)", "rev_btn": "Revisar texto", "ej_malo": "Cargar un ejemplo con riesgos", "ej_bueno": "Cargar un ejemplo correcto",
           "rtxt": {"ok": "Sin frases de riesgo y con los avisos habituales. Aun así, lo revisa el abogado.", "resumen": "{h} frases a revisar · faltan {f} avisos", "faltan": "Avisos que faltan:"},
           "plan_h": "Plan de cuidado · US$149/mes", "plan_p": "La web hay que cuidarla: cambian los plugins, los banners y los textos. Es el plan de cuidado N9 adaptado a despachos y contratistas.", "plan_l": "Ver el plan de cuidado N9",
           "pasos_h": "Cómo funciona", "pasos": ["Llamada de 15 minutos y cuestionario: áreas o servicios, estados, contenido existente.", "Cotización cerrada dentro del paquete, 50 % para empezar.",
                                                 "Construyo la web EN/ES sobre la plantilla de referencia y paso las comprobaciones (axe, consentimiento, formulario, avisos).", "El abogado responsable (o el dueño) revisa y aprueba cada texto. Nada se publica sin esa aprobación.",
                                                 "Lanzamiento, informe con los resultados medidos y empieza el plan de cuidado."],
           "no_h": "Lo que no hago", "no": ["Dar asesoría legal ni decirle qué permite su colegio de abogados", "Escribir resultados prometidos, reseñas o testimonios falsos", "Responder a los clientes automáticamente: una persona aprueba cada respuesta", "Prometer posiciones en Google ni cumplimiento legal"],
           "docs_h": "Plantillas y documentos", "faq_h": "Preguntas",
           "faq": [("¿Por qué US$149 al mes?", "Es el plan de cuidado Plus de N9 (US$129) más lo que este tipo de web necesita cada mes: volver a probar el banner de consentimiento con y sin GPC, revisar los avisos de publicidad tras cada cambio y un envío de prueba del formulario."),
                   ("¿Puedo usar mi dominio y mi hosting actuales?", "Sí. El montaje de referencia corre en Vercel, pero la web es HTML estático y funciona en casi cualquier hosting; el formulario necesita una pequeña función serverless o su proveedor de formularios actual."),
                   ("¿Usan Google Analytics?", "Solo si usted lo quiere, y solo se carga en los modos que el visitante acepta. Por defecto todo está denegado y, con GPC, la publicidad sigue denegada."),
                   ("¿De quién es la web y el perfil de Google?", "Suyos. Yo trabajo como administrador, nunca como propietario, y el código queda en su cuenta.")],
           "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)"},
}


def head(lang, t):
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(t["title"])}</title><meta name="description" content="{E(t["desc"])}"><link rel="canonical" href="{URL}{t["path"]}">
<meta property="og:title" content="{E(t["title"])}"><meta property="og:description" content="{E(t["desc"])}"><meta property="og:image" content="{URL}/og.png">
<meta name="theme-color" content="#2a0f14"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">
<link rel="alternate" hreflang="en" href="{URL}/shielded-websites/"><link rel="alternate" hreflang="es" href="{URL}/es/web-blindada/"><link rel="alternate" hreflang="x-default" href="{URL}/shielded-websites/">"""


def ficha(lang, t, m) -> str:
    es = lang == "es"
    lh = " · ".join(str(x) for x in m["lighthouse_servicio"])
    f = t["ficha"]
    filas = [("axe", str(m["axe_violaciones"]), f["axe"][1].format(n=m["axe_paginas_x_temas"])),
             ("consent", f'{m["consentimiento"][0]}/{m["consentimiento"][1]}', f["consent"][1]),
             ("gpc", str(m["gpc_pixeles_publicidad"]), f["gpc"][1].format(s=m["gpc_ad_storage"])),
             ("ads", m["publicidad_abogados"], f["ads"][1]),
             ("api", f'{m["api_formulario"][0]}/{m["api_formulario"][1]}', f["api"][1]),
             ("lh", lh, f["lh"][1].format(f=m["lighthouse_fecha"]))]
    celdas = "".join(f'<li data-medida="{k}"><span class="valor">{E(v)}</span><span class="que">{E(f[k][0])}</span><span class="fuente">{E(src)}</span></li>' for k, v, src in filas)
    return (f'<h2 class="ficha-h">{t["ficha_h"]}</h2><ul class="ficha">{celdas}</ul>'
            f'<p class="sello"><a href="{PP20_REPO}/blob/main/verificacion/resultados.json">{t["sello"]}</a> · <a href="{PP20}/{"es/" if es else ""}">{"pp20-web-blindada.vercel.app"}</a></p>')


def page(lang: str, m: dict) -> str:
    t, es = T[lang], lang == "es"
    fmt = (lambda n: f"{n:,}".replace(",", ".")) if es else (lambda n: f"{n:,}")
    quien = "".join(f'<div class="tarjeta"><h3>{E(n)}</h3><p>{E(d)}</p><p><a href="{PP20}/demo/{demo}/{"es/" if es else ""}">{t["demo_ley"] if demo == "ceiba" else t["demo_techo"]}</a></p></div>' for n, d, demo in t["quien"])
    sino = lambda name, defecto="no": (f'<select id="f-{name}" name="{name}" data-etiqueta="{E(t["f"][name])}">'
                                       + "".join(f'<option value="{v}"{" selected" if v == defecto else ""}>{t[v]}</option>' for v in ("no", "si")) + "</select>")
    sectores = "".join(f'<option value="{k}">{E(v[lang])}</option>' for k, v in EST.SECTORES.items())
    contenido = "".join(f'<option value="{k}">{E(v)}</option>' for k, v in t["contenido"].items())
    form = (f'<label for="f-sector">{t["f"]["sector"]}</label><select id="f-sector" name="sector" data-etiqueta="{E(t["f"]["sector"])}">{sectores}</select>'
            f'<label for="f-paginas">{t["f"]["paginas"]}</label><input id="f-paginas" name="paginas" type="number" min="1" max="10" value="3" inputmode="numeric" data-etiqueta="{E(t["f"]["paginas"])}">'
            f'<div class="fila" id="fila-estados"><label for="f-estados">{t["f"]["estados"]}</label><input id="f-estados" name="estados" type="number" min="1" max="4" value="1" inputmode="numeric" data-etiqueta="{E(t["f"]["estados"])}"></div>'
            f'<label for="f-contenido">{t["f"]["contenido"]}</label><select id="f-contenido" name="contenido" data-etiqueta="{E(t["f"]["contenido"])}">{contenido}</select>'
            f'<label for="f-gbp">{t["f"]["gbp"]}</label>{sino("gbp")}'
            f'<label for="f-plan">{t["f"]["plan"]}</label>{sino("plan", "si")}')
    salida = (f'<div><dt>{t["out"]["montaje"]}</dt><dd><span id="e-montaje">—</span><span class="nota" id="e-nota"></span></dd></div>'
              + "".join(f'<div><dt>{t["out"][k]}</dt><dd id="e-{k}">—</dd></div>' for k in ("dias", "mensual", "anio")))
    datos_e = {k: getattr(EST, k) for k in ("BASE", "PAGINAS_INCLUIDAS", "PAGINA_EXTRA", "ESTADO_EXTRA", "CONTENIDO", "GBP", "TOPE", "MENSUAL", "DIAS_BASE", "DIAS_REVISION_ABOGADO", "DIAS_CONTENIDO")}
    datos_e["textos"] = t["txt"]
    datos_r = {k: getattr(REV, k) for k in ("REGLAS", "REQUERIDOS", "RESULTADOS_PREVIOS", "NEGACION", "VENTANA", "EJEMPLOS")}
    datos_r["textos"] = t["rtxt"]
    js = lambda d: json.dumps(d, ensure_ascii=False).replace("</", "<\\/")
    reglas = "".join(f"<li><h3>{E(a)}</h3><p>{E(b)}</p></li>" for a, b in t["reg"])
    docs = "".join(f'<li><a href="/docs/{f}">{E(es_n if es else en_n)}</a></li>' for f, en_n, es_n in DOCS)
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in t["faq"])
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"], "areaServed": "US", "availableLanguage": ["en", "es"],
          "offers": [{"@type": "Offer", "name": "Setup", "priceCurrency": "USD", "priceSpecification": {"@type": "PriceSpecification", "minPrice": 600, "maxPrice": EST.TOPE, "priceCurrency": "USD"}},
                     {"@type": "Offer", "name": "Care plan", "price": EST.MENSUAL, "priceCurrency": "USD"}],
          "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL}}
    return head(lang, t) + f"""
<script type="application/ld+json">{js(ld)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span class="tag">{t["tag"]}</span><a href="{t["other"]}" hreflang="{"en" if es else "es"}" lang="{"en" if es else "es"}">{t["ol"]}</a></div>
<div class="hero"><p class="exp">{t["exp"]}</p><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p>
<p class="acciones"><a class="cta" href="#estimador-h">{t["cta"]}</a><a class="cta sec" href="{CAL}">{t["cta2"]}</a></p>{ficha(lang, t, m)}</div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-quien"><h2 id="h-quien">{t["quien_h"]}</h2><div class="dos">{quien}</div></section>
<section aria-labelledby="h-inc"><h2 id="h-inc">{t["inc_h"]}</h2><ul class="incluye">{"".join(f"<li>{E(x)}</li>" for x in EST.INCLUYE[lang])}</ul></section>
<section aria-labelledby="estimador-h"><h2 id="estimador-h">{t["est_h"]}</h2><p class="lead">{E(t["est_p"])}</p>
<div class="cfg"><form id="estimador" class="form-cfg">{form}<button class="cta" type="submit">{t["est_btn"]}</button></form><dl class="cfg-out" aria-live="polite">{salida}</dl></div>
<script type="application/json" id="datos-estimador">{js(datos_e)}</script></section>
<section aria-labelledby="h-reg"><h2 id="h-reg">{t["reg_h"]}</h2><p class="lead">{E(t["reg_p"])}</p><ul class="reglas">{reglas}</ul>
<h3 id="h-rev">{t["rev_h"]}</h3><p class="lead">{E(t["rev_p"])}</p>
<div class="cfg"><form id="revisor" class="form-cfg" aria-labelledby="h-rev"><label for="r-texto">{t["rev_lbl"]}</label><textarea id="r-texto" name="texto" maxlength="5000"></textarea>
<div class="botones"><button class="cta" type="submit">{t["rev_btn"]}</button><button class="cta sec" type="button" data-ejemplo="malo">{t["ej_malo"]}</button><button class="cta sec" type="button" data-ejemplo="bueno">{t["ej_bueno"]}</button></div></form>
<div class="r-out" id="r-salida" aria-live="polite"></div></div>
<script type="application/json" id="datos-revisor">{js(datos_r)}</script></section>
<section aria-labelledby="h-plan"><h2 id="h-plan">{t["plan_h"]}</h2><p class="lead">{E(t["plan_p"])}</p>
<div class="plan"><h3>{E(EST.PLAN["nombre"][lang])}</h3><p class="precio"><b>US${fmt(EST.MENSUAL)}</b>{t["txt"]["mes"]}</p><ul>{"".join(f"<li>{E(x)}</li>" for x in EST.PLAN["incluye"][lang])}</ul>
<p><a href="{N9}{"/es/plan-de-cuidado/" if es else "/care-plan/"}">{t["plan_l"]}</a></p></div></section>
<section aria-labelledby="h-pasos"><h2 id="h-pasos">{t["pasos_h"]}</h2><ol class="pasos">{"".join(f"<li>{E(x)}</li>" for x in t["pasos"])}</ol>
<h3>{t["no_h"]}</h3><ul class="no">{"".join(f"<li>{E(x)}</li>" for x in t["no"])}</ul></section>
<section aria-labelledby="h-docs"><h2 id="h-docs">{t["docs_h"]}</h2><ul>{docs}</ul></section>
<section aria-labelledby="h-faq"><h2 id="h-faq">{t["faq_h"]}</h2>{faq}</section>
<section id="contacto" aria-labelledby="h-c"><h2 id="h-c">{"Contacto" if es else "Contact"}</h2><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="{CAL}">{t["cta2"]}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="{REPO}">GitHub</a></p></footer><script src="/estimador.js"></script><script src="/revisor.js"></script></body></html>"""


def main():
    m = medidas()
    if SITE.exists():
        shutil.rmtree(SITE)
    for d in ("es/web-blindada", "shielded-websites", "docs/plantillas"):
        (SITE / d).mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("site.css", "estimador.js", "revisor.js", "favicon.svg", "vercel.json", "og.png"):
        if (ROOT / "web" / f).exists():
            shutil.copy(ROOT / "web" / f, SITE / f)
    for f, *_ in DOCS:
        src = ROOT / ("docs" if f.startswith("REGLAS") else "negocio") / f
        shutil.copy(src, SITE / "docs" / f)
    for lang, rutas in (("en", ("", "shielded-websites")), ("es", ("es", "es/web-blindada"))):
        for r in rutas:
            (SITE / r / "index.html").write_text(page(lang, m), encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in ("/shielded-websites/", "/es/web-blindada/")) + "</urlset>\n", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import creem  # enlaces de pago de Creem (negocio/creem-links.json)
    print("enlaces de Creem en", creem.inyectar(ROOT), "páginas")
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
