# DECISIONES · N18

| Fecha | Decisión | Por qué |
|---|---|---|
| 2026-12-02 | N18 es la **web bilingüe blindada para abogados y contratistas hispanos + plan de cuidado N9** (lista auditada), no los videos SaaS programáticos del prompt original. | La lista auditada lo reemplaza: el original no tenía urgencia y este comparte código con los motores (PP1 accesibilidad, PP11/P10 consentimiento) vía PP20. |
| 2026-12-02 | No se construye otra plantilla: N18 es la **página de venta** y el paquete comercial; la prueba técnica es PP20 y se enlaza (sin modificarla). | Evita duplicar código; las cifras de la cabecera salen de los resultados reales de PP20 y un test comprueba que coinciden. |
| 2026-12-02 | Montaje: base US$750 despacho / US$600 contratista, +US$60 por página extra (3 incluidas), +US$90 por estado de licencia extra, +US$100/200 por contenido a migrar, +US$100 perfil de Google; por encima de US$1.200 → cotización a medida. **[inferencia]** | El rango US$600–1.200 es de la lista auditada y PP23; el desglose es propuesta mía. **Jeremy debe aprobarlo.** |
| 2026-12-02 | Plan de cuidado **US$149/mes** = plan Plus de N9 (US$129) + prueba mensual de consentimiento/GPC, revisión de avisos tras cada cambio y envío de prueba del formulario. **[inferencia]** | La lista fija US$149 pero N9 publica 79/129/199; se resuelve como un plan propio basado en Plus. **Jeremy debe aprobarlo.** Trabajo extra US$45/h (igual que N9). |
| 2026-12-02 | Plazos: 10 días hábiles base, +3 para la ronda de revisión del abogado, +1 por página extra, +2 por estado extra. **[inferencia]** | Realistas para una persona; a confirmar con el primer cliente. |
| 2026-12-02 | Herramientas: estimador **y** revisor de textos de publicidad de abogados, ambos con la lógica en Python y JS comparada por tests. | El revisor demuestra en vivo cómo la plantilla respeta las reglas del colegio sin dar asesoría legal; ignora promesas negadas («no garantizan») y no cruza frases. |
| 2026-12-02 | Explicación de las reglas del colegio: ABA Model Rules 7.1–7.3 y, como ejemplos, Texas (Parte VII) y Florida (capítulo 4-7), sin citar textos ni decidir qué permite un estado. | Lo pide la tarea; se marca «no es asesoría legal» en página, docs y contrato. No se abrieron las reglas en esta sesión: el abogado del cliente confirma la versión vigente (está en el cuestionario). |
| 2026-12-02 | No se cita literalmente el aviso de no especialización de Texas (lo hacía PP20). | Contiene una palabra vetada por el brief; las plantillas dejan un campo para la redacción oficial del estado. |
| 2026-12-02 | Demo de referencia con los nombres ficticios de PP20 («Ceiba Immigration Law», «Techos Yaque Roofing») en lugar de «Despacho Rivera»/«Techos Cibao» de PP23. | Decisión de PP20: existen negocios reales con nombres parecidos. |
| 2026-12-02 | Fuentes: Spectral 600, Mulish 400/700, Spline Sans Mono 500 (Fontsource vía jsDelivr, OFL-1.1). | No usadas en otros repos; Spectral da tono de documento legal. |
| 2026-12-02 | Cabecera «ficha de inspección» granate y latón con sello «medido, no prometido». | Hallmark propio con datos reales; el lema resume el posicionamiento frente a agencias que prometen. |

## 2026-12-02 · Precios aprobados y Creem

- **Precios aprobados por delegación**: Jeremy delegó la aprobación en el chat el 2026-12-02 («sé tú el juez»). Se aprueban los precios ya publicados; se revisan tras el primer cliente real con horas medidas.
- Productos creados en Creem (merchant of record, tienda Jeiperd, modo live, categoría fiscal «Digital goods or service»). Solo productos de precio fijo; lo que es «desde» o a medida sigue por presupuesto.
- La página muestra una sección «Contratar / Buy» generada por `scripts/creem.py` a partir de `negocio/creem-links.json`.

| Producto | Precio | Enlace de pago |
|---|---|---|
| Shielded website care plan | US$149/mes | https://www.creem.io/payment/prod_1WcSsSkAwfEwaCQBNdtebw |

