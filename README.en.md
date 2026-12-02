# N18 · Bilingual “shielded” websites for Hispanic law offices and contractors + care plan

A service by Jeremy López (Jeiperd Solutions): a bilingual EN/ES website that is **accessible (WCAG 2.2 AA)**, **private by default** (Consent Mode v2 + Global Privacy Control), with an intake form where **a person approves every reply** and, for law offices, the **attorney-advertising notices built into the template**. **US$600–1,200 setup + US$149/month care plan** (adapted N9 plan).

Page: https://n18-web-blindada-abogados.vercel.app/shielded-websites/ · Español: https://n18-web-blindada-abogados.vercel.app/es/web-blindada/

Built on: the PP20 reference build (https://pp20-web-blindada.vercel.app) and the N9 care plan (https://n09-plan-cuidado-web.vercel.app/care-plan/).

- **Hallmark “inspection sheet”** with 6 REAL measurements read from PP20's results (axe 0 over 21 page × theme runs, consent 4/4, 0 ad pixels with GPC, bar-advertising checks 10/10, intake API 6/6, Lighthouse 100 × 4). A test keeps them in sync.
- **Estimator** for setup + plan, same logic in Python and JS, compared with `node`.
- **Advertising text reviewer** (EN/ES): flags promised results, “expert/specialist”, unverifiable comparisons, “notario”, case results without the prior-results notice, and missing notices. Runs in the browser. **Not legal advice**: the responsible attorney decides.
- Docs: [bar advertising rules and how the template follows them](docs/REGLAS-PUBLICIDAD-ABOGADOS.md), notice blocks, contract, questionnaire.

Results (`verificacion/resultados.json`): axe 0 (4 routes × light/dark), estimator and reviewer in the browser match Python, mobile 390 px without horizontal scroll, no inline styles/scripts (strict CSP), 12/12 tests.

```
python scripts/build_site.py && python scripts/verify_site.py && python -m unittest discover -s tests -t .
```

MIT license.
