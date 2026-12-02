"""Revisor de textos de publicidad de abogados (EN/ES). Señala frases de riesgo y avisos que faltan para que el abogado
responsable las revise. NO es asesoría legal ni decide qué permite el colegio de abogados de cada estado.
Fuente única: la página incrusta REGLAS y REQUERIDOS en JSON y web/revisor.js aplica exactamente la misma lógica
(los patrones solo usan sintaxis común a Python y JavaScript y se aplican al texto en minúsculas, en modo ASCII)."""
from __future__ import annotations

import re

REGLAS = [
    {"id": "promesa", "negable": True,
     "patrones": [r"guarante\w*", r"garantiz\w*", r"we will win", r"we always win", r"win your case", r"ganaremos", r"siempre ganamos", r"ganamos su caso",
                  r"100\s?%", r"asegur\w* (el|su|un) (resultado|caso)"],
     "en": "Promises or implies a result. Bar rules generally forbid this.", "es": "Promete o insinúa un resultado. Las reglas de los colegios de abogados en general lo prohíben."},
    {"id": "experto", "negable": False,
     "patrones": [r"\bexperts?\b", r"\bexpert[oa]s?\b", r"\bspeciali[sz]\w*", r"\bespecialista\w*", r"\bespecializad\w*"],
     "en": "“Expert” or “specialist” usually needs a board specialization the state recognizes. Ask the attorney.", "es": "«Experto» o «especialista» suele exigir una especialización reconocida por el estado. Consultar con el abogado."},
    {"id": "comparacion", "negable": False,
     "patrones": [r"the best", r"number one", r"#\s?1\b", r"top[- ]rated", r"los mejores", r"las mejores", r"el mejor", r"la mejor", r"número uno", r"numero uno"],
     "en": "Comparison that cannot be verified.", "es": "Comparación que no se puede verificar."},
    {"id": "notario", "negable": False,
     "patrones": [r"\bnotari[oa]s?\b"],
     "en": "“Notario” misleads Spanish speakers: in the US a notary public cannot give legal advice.", "es": "«Notario» confunde: en EE. UU. un notary public no puede dar asesoría legal."},
    {"id": "resultado", "negable": False,
     "patrones": [r"\$\s?\d[\d,.]*", r"\d+\s?(million|millones)", r"\brecovered\b", r"\brecuperamos\b", r"\bsettlements?\b", r"\bverdicts?\b", r"\bveredictos?\b"],
     "en": "Mentions a case result: it needs the “prior results” notice next to it.", "es": "Menciona un resultado de un caso: necesita al lado el aviso de «resultados anteriores»."},
]

REQUERIDOS = [
    {"id": "publicidad", "cualquiera": ["attorney advertising", "publicidad de abogados"],
     "en": "“Attorney advertising” label", "es": "Etiqueta «Publicidad de abogados»"},
    {"id": "responsable", "cualquiera": ["responsible attorney", "abogado responsable", "abogada responsable"],
     "en": "Name of the responsible attorney", "es": "Nombre del abogado o abogada responsable"},
    {"id": "sin_relacion", "cualquiera": ["attorney-client relationship", "relación abogado-cliente", "relacion abogado-cliente"],
     "en": "“Contacting us does not create an attorney-client relationship”", "es": "«Contactarnos no crea una relación abogado-cliente»"},
]
RESULTADOS_PREVIOS = {"id": "resultados_previos", "cualquiera": ["prior results", "past results", "resultados anteriores", "resultados previos"],
                      "en": "“Prior results do not guarantee a similar outcome” (because a result is mentioned)",
                      "es": "«Los resultados anteriores no garantizan un resultado similar» (porque se menciona un resultado)"}

NEGACION = r"(\bnot\b|\bno\b|\bnever\b|\bnunca\b|n't\b|\bni\b)"
VENTANA = 30


def _negado(t: str, inicio: int) -> bool:
    prefijo = t[max(0, inicio - VENTANA):inicio]
    for sep in ".!?\n":
        if sep in prefijo:
            prefijo = prefijo[prefijo.rindex(sep) + 1:]
    return re.search(NEGACION, prefijo, re.ASCII) is not None


def revisar(texto: str) -> dict:
    t = (texto or "").lower()
    hallazgos = []
    for r in REGLAS:
        for p in r["patrones"]:
            for m in re.finditer(p, t, re.ASCII):
                if m.group(0) and not (r["negable"] and _negado(t, m.start())):
                    hallazgos.append({"regla": r["id"], "texto": m.group(0)})
    requeridos = REQUERIDOS + ([RESULTADOS_PREVIOS] if any(h["regla"] == "resultado" for h in hallazgos) else [])
    faltan = [q["id"] for q in requeridos if not any(x in t for x in q["cualquiera"])]
    return {"hallazgos": hallazgos, "faltan": faltan, "ok": not hallazgos and not faltan}


EJEMPLOS = {
    "malo": {"en": "We are the best immigration lawyers in Houston! We guarantee your green card. Asylum experts. We recovered $2.5 million for a client. Notario available on Saturdays.",
             "es": "¡Somos los mejores abogados de inmigración de Houston! Garantizamos su green card. Expertos en asilo. Recuperamos $2.5 millones para un cliente. Notario disponible los sábados."},
    "bueno": {"en": "Attorney advertising. Responsible attorney: Ana Ceiba (demo), licensed in Texas. We help with family petitions, DACA renewals and citizenship. Prior results do not guarantee a similar outcome. Contacting us does not create an attorney-client relationship.",
              "es": "Publicidad de abogados. Abogada responsable: Ana Ceiba (demo), con licencia en Texas. Ayudamos con peticiones familiares, renovaciones de DACA y ciudadanía. Los resultados anteriores no garantizan un resultado similar. Contactarnos no crea una relación abogado-cliente."},
}
