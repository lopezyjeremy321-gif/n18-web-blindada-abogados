# N18 · Web bilingüe blindada para despachos de abogados y contratistas hispanos + plan de cuidado

> **¿Lo quieres hecho en tu negocio?** Este repositorio es la demo de un servicio de Jeiperd Solutions:
> [Web bilingüe para despachos y contratistas, desde $600](https://jeiperd-servicios.vercel.app/es/web-blindada/) · [English](https://jeiperd-servicios.vercel.app/shielded-website/)

Servicio de Jeremy López (Jeiperd Solutions): web bilingüe EN/ES **accesible (WCAG 2.2 AA)**, **privada por defecto** (Consent Mode v2 + Global Privacy Control), con formulario de captación en el que **una persona aprueba cada respuesta** y, para despachos, con los **avisos de publicidad de abogados dentro de la plantilla**. **US$600–1.200 de montaje + plan de cuidado de US$149/mes** (plan N9 adaptado).

Página: https://n18-web-blindada-abogados.vercel.app/es/web-blindada/ · English: https://n18-web-blindada-abogados.vercel.app/shielded-websites/

> **Reemplaza al N18 original** (videos SaaS programáticos): la lista auditada lo cambió por este servicio, que reutiliza la prueba técnica **PP20** y el plan de cuidado **N9**.

Pruebas en las que se apoya:
- Montaje de referencia (PP20): https://pp20-web-blindada.vercel.app · demos de despacho y de techos (empresas ficticias).
- Plan de cuidado (N9): https://n09-plan-cuidado-web.vercel.app/es/plan-de-cuidado/

![Página en oscuro](docs/capturas/pagina-oscuro.png)

## Qué hay en la página
- **Cabecera «ficha de inspección»** con 6 mediciones REALES de PP20 leídas de su `verificacion/resultados.json` y de su Lighthouse: 0 violaciones de axe (21 páginas × tema), consentimiento 4/4, 0 píxeles de publicidad con GPC, publicidad de abogados 10/10, API del formulario 6/6, Lighthouse 100 · 100 · 100 · 100. Un test comprueba que coinciden.
- **Estimador** de montaje + plan (tipo de negocio, páginas, estados de licencia, contenido a migrar, perfil de Google, plan). La misma lógica en Python (`blindada/estimador.py`) y JS (`web/estimador.js`), comparadas con `node`.
- **Revisor de textos de publicidad de abogados** (EN/ES): marca promesas de resultados, «experto/especialista», comparaciones, «notario» y resultados sin aviso, y los avisos que faltan. Ignora las promesas negadas. Corre en el navegador. **No es asesoría legal.** Python = JS con test.
- Reglas de publicidad explicadas (sin asesoría legal) y cómo las respeta la plantilla: [docs/REGLAS-PUBLICIDAD-ABOGADOS.md](docs/REGLAS-PUBLICIDAD-ABOGADOS.md).
- Bloques de avisos EN/ES para [despachos](negocio/plantillas/AVISOS-ABOGADOS.md) y [contratistas](negocio/plantillas/TEXTOS-CONTRATISTA.md), [contrato](negocio/CONTRATO.md), [cuestionario](negocio/CUESTIONARIO.md), prospección y textos de plataformas (borradores).

![Revisor](docs/capturas/revisor.png)

## Resultados (`verificacion/resultados.json`)
| Medición | Resultado |
|---|---|
| axe (WCAG 2.2 AA + buenas prácticas), 4 rutas × claro/oscuro, con el revisor mostrando resultados | 0 violaciones |
| Estimador en el navegador (despacho, 5 páginas, 2 estados, contenido, perfil de Google, plan) = Python | US$1.160 · 19 días hábiles · US$149/mes · US$2.948 el primer año |
| Revisor en el navegador = Python | ejemplo con riesgos 7 frases + 4 avisos faltan; ejemplo correcto 0 + 0; texto escrito a mano 2 + 2 |
| Móvil 390 px sin scroll horizontal | sí |
| HTML compatible con la CSP (sin estilos ni scripts en línea) | sí |
| Pruebas (contraste, JS = Python ×2, reglas, ejemplos, cifras de PP20, palabras prohibidas, correos) | 12/12 |

## Cómo correrlo
```
pip install -r requirements.txt
python scripts/build_site.py      # lee ../pp20-web-blindada si está al lado; si no, usa datos/pp20-medidas.json
python scripts/verify_site.py     # puerto 4690
python -m unittest discover -s tests -t .
```

Autor: Jeremy López · Jeiperd Solutions · English: [README.en.md](README.en.md) · Licencia MIT
