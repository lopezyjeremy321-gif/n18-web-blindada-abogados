"""Fuente única del estimador de N18 (web bilingüe blindada + plan de cuidado). La página incrusta estas constantes en JSON y
web/estimador.js repite la lógica; tests/test_n18.py compara ambas con node.
Rango de la lista auditada: US$600–1.200 de montaje + US$149/mes. El desglose por partes es inferencia: Jeremy debe aprobarlo."""
from __future__ import annotations

BASE = {"abogado": 750, "contratista": 600}          # [inferencia] el despacho lleva más trabajo de avisos y revisión
PAGINAS_INCLUIDAS = 3                                # páginas de servicio / área de práctica incluidas (cada una EN + ES)
PAGINA_EXTRA = 60                                    # [inferencia] por página extra (EN + ES)
ESTADO_EXTRA = 90                                    # [inferencia] por estado de licencia adicional (avisos y lista de control propios)
CONTENIDO = {"nuevo": 0, "hasta10": 100, "mas10": 200}   # [inferencia] reescribir/traducir contenido existente
GBP = 100                                            # [inferencia] perfil de Google como complemento
TOPE = 1200                                          # por encima: cotización a medida
MENSUAL = 149                                        # plan de cuidado N9 adaptado (lista auditada)
DIAS_BASE = 10
DIAS_REVISION_ABOGADO = 3                            # una ronda de revisión del abogado responsable
DIAS_CONTENIDO = {"nuevo": 0, "hasta10": 1, "mas10": 2}

SECTORES = {"abogado": {"en": "Law office (immigration, injury, family)", "es": "Despacho de abogados (inmigración, lesiones, familia)"},
            "contratista": {"en": "Contractor (roofing, remodeling, HVAC…)", "es": "Contratista (techos, remodelación, aire acondicionado…)"}}

INCLUYE = {"en": ["Bilingual EN/ES site, same content in both languages", "WCAG 2.2 AA: axe 0 violations in light and dark, keyboard and screen-reader pass",
                  "Consent Mode v2 with everything denied by default; Global Privacy Control honored", "Intake form with accessible validation, no CAPTCHA; every reply is a draft a person approves",
                  "Structured data (LegalService / contractor type) and consistent name, address, phone", "Bar-advertising notice blocks and checklist (law offices)"],
           "es": ["Sitio bilingüe EN/ES, con el mismo contenido en los dos idiomas", "WCAG 2.2 AA: axe con 0 violaciones en claro y oscuro, revisión con teclado y lector de pantalla",
                  "Consent Mode v2 con todo denegado por defecto; se respeta Global Privacy Control", "Formulario de captación con validación accesible y sin CAPTCHA; cada respuesta es un borrador que aprueba una persona",
                  "Datos estructurados (LegalService / tipo de contratista) y nombre, dirección y teléfono coherentes", "Bloques de avisos y lista de control de publicidad de abogados (despachos)"]}

PLAN = {"precio": MENSUAL, "base_n9": "plus",
        "nombre": {"en": "Shielded care plan", "es": "Plan de cuidado blindado"},
        "incluye": {"en": ["Everything in the N9 Plus care plan (US$129): backups with tested restore, updates in staging with rollback, uptime and TLS, weekly axe scan, monthly report EN/ES, 2 h of changes",
                           "Monthly re-test of the consent banner: default denied, accept, reject and GPC",
                           "After every content change: the bar-advertising notices are re-checked in both languages before publishing",
                           "Monthly test submission of the intake form (reaches the approval queue, nothing auto-replies)"],
                    "es": ["Todo lo del plan de cuidado Plus de N9 (US$129): copias con restauración probada, actualizaciones en staging con vuelta atrás, disponibilidad y TLS, revisión semanal con axe, informe mensual ES/EN y 2 h de cambios",
                           "Nueva prueba mensual del banner de consentimiento: denegado por defecto, aceptar, rechazar y GPC",
                           "Tras cada cambio de contenido: se vuelven a revisar los avisos de publicidad de abogados en los dos idiomas antes de publicar",
                           "Envío de prueba mensual del formulario (llega a la cola de aprobación; nada responde solo)"]}}


def estimar(sector: str = "abogado", paginas: int = 3, estados: int = 1, contenido: str = "nuevo", gbp: bool = False, plan: bool = True) -> dict:
    s = sector if sector in BASE else "abogado"
    p = max(1, min(10, int(paginas or 1)))
    e = max(1, min(4, int(estados or 1))) if s == "abogado" else 1
    c = contenido if contenido in CONTENIDO else "nuevo"
    extra_p = max(0, p - PAGINAS_INCLUIDAS)
    montaje = BASE[s] + PAGINA_EXTRA * extra_p + ESTADO_EXTRA * (e - 1) + CONTENIDO[c] + (GBP if gbp else 0)
    dias = DIAS_BASE + (DIAS_REVISION_ABOGADO if s == "abogado" else 0) + extra_p + 2 * (e - 1) + DIAS_CONTENIDO[c] + (1 if gbp else 0)
    mensual = MENSUAL if plan else 0
    return {"montaje": montaje, "a_medida": montaje > TOPE, "dias": dias, "mensual": mensual, "primer_anio": montaje + 12 * mensual}
