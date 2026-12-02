# AGENTS.md · N18 Web bilingüe blindada para abogados y contratistas

Servicio sobre la prueba técnica PP20 (`../pp20-web-blindada`, no modificar desde aquí) y el plan de cuidado N9 (`../n09-plan-cuidado-web`).

| Qué | Dónde / comando |
|---|---|
| Precios y estimador (fuente única) | `blindada/estimador.py` (la página incrusta las constantes; `web/estimador.js` repite la lógica y los tests comparan) |
| Revisor de publicidad de abogados (fuente única de reglas) | `blindada/revisor.py` (las reglas van en JSON a la página; `web/revisor.js` aplica la misma lógica) |
| Cifras de la cabecera | `scripts/build_site.py` las lee de PP20 y guarda `datos/pp20-medidas.json` |
| Página /shielded-websites/ (también /) y /es/web-blindada/ (también /es/) | `python scripts/build_site.py` → `site/` (Vercel `n18-web-blindada-abogados`, Root Directory `site`, sin build) |
| Verificación (puerto 4690; rango 4690–4699) | `python scripts/verify_site.py` → `verificacion/resultados.json` |
| Pruebas | `python -m unittest discover -s tests -t .` |

## Reglas
- **No dar asesoría legal.** Nunca escribir que algo «cumple» las reglas de un colegio de abogados: el abogado responsable decide y aprueba cada texto en cada idioma.
- Los patrones del revisor solo con sintaxis común a Python y JS (se aplican al texto en minúsculas, modo ASCII). Cambiar una regla = cambiar `revisor.py` y correr los tests.
- Palabras vetadas en todo el repo: las de `tests/test_n18.py` (`PROHIBIDAS`). Por eso no se cita el aviso de no especialización de Texas literalmente.
- Prohibido sin aprobación de Jeremy: enviar prospección, publicar en plataformas, crear productos en Creem, firmar.
