# Reglas de publicidad de abogados: qué hacen las plantillas · Bar advertising rules: what the templates do

> **No es asesoría legal / Not legal advice.** Jeremy López no es abogado. Cada estado de EE. UU. tiene sus propias reglas de conducta profesional y su propia forma de aplicarlas. **El abogado responsable del despacho decide qué se publica y aprueba cada texto, en cada idioma.** Este documento explica cómo está diseñada la plantilla para que los requisitos habituales sean difíciles de romper; no dice qué permite un estado concreto.

## 1. De dónde vienen las reglas (para orientarse, no para decidir)
- La mayoría de los estados basa sus reglas en las **Model Rules of Professional Conduct de la ABA**, reglas 7.1 a 7.3 (comunicaciones sobre los servicios del abogado, publicidad y solicitación). Cada estado las adopta con cambios.
- Algunos estados tienen procedimientos propios y más estrictos. Ejemplos conocidos: **Texas** (Parte VII de las Texas Disciplinary Rules of Professional Conduct y el Advertising Review Department del State Bar of Texas) y **Florida** (capítulo 4-7 de las Rules Regulating The Florida Bar). En algunos estados hay que **presentar** ciertos anuncios o webs para revisión, o **guardar copias** durante un tiempo.
- Las reglas cambian. Antes de cada cliente: el abogado confirma la versión vigente de su estado y lo anota en el cuestionario (`negocio/CUESTIONARIO.md`).

## 2. Lo que la plantilla impone (por diseño)
| Requisito habitual | Cómo lo resuelve la plantilla |
|---|---|
| No prometer ni insinuar resultados | No hay ningún bloque de texto con promesas. Los resultados de casos solo se pueden mostrar con el componente «resultado», que siempre imprime el aviso de resultados anteriores al lado. |
| Etiqueta de publicidad | «Attorney advertising / Publicidad de abogados» fija en el pie de todas las páginas (y donde el estado lo pida). |
| Abogado responsable y estados de licencia | Campos obligatorios de la plantilla: si están vacíos, la página no se genera. |
| Ubicación de la oficina | En el pie y en los datos estructurados (LegalService). |
| Sin relación abogado-cliente por contactar | Junto al formulario y en el pie, en EN y ES. El formulario además pide no enviar información confidencial. |
| Especialización | La plantilla no usa «expert/experto» ni «specialist/especialista». Si el abogado tiene una especialización reconocida por su estado, se añade con el texto exacto que fija el estado; si no la tiene y el estado exige un aviso de no especialización, se añade ese aviso con la redacción oficial. |
| Comparaciones | Nada de «the best / los mejores / #1» ni distinciones de pago presentadas como mérito. |
| «Notario» | Nunca se usa. Para el público hispano, la web aclara que un notary public en EE. UU. no es abogado y no puede dar asesoría legal. |
| Mismo contenido en los dos idiomas | Cada bloque existe en EN y ES con el mismo significado; el revisor se pasa a las dos versiones y el abogado aprueba ambas. |
| Testimonios | Solo si el estado los permite y con sus condiciones; nunca inventados; si mencionan resultados, llevan el aviso. Por defecto la plantilla **no** incluye testimonios. |
| Fotos | Si aparecen actores o modelos, se dice. Por defecto, fotos reales del equipo o ninguna. |
| Archivo | Cada versión publicada se guarda (copia HTML con fecha) durante el plazo que indique el abogado. |
| Respuestas a clientes | El formulario nunca responde con asesoría: genera un borrador que aprueba una persona del despacho (flujo de PP20). |

## 3. Comprobaciones automáticas (ayudan, no deciden)
- **Revisor de textos** (en la página y en `blindada/revisor.py`): marca promesas, «experto/especialista», comparaciones, «notario» y menciones de resultados sin aviso, y comprueba que estén la etiqueta de publicidad, el abogado responsable y el aviso de «no crea una relación abogado-cliente». Ignora las promesas negadas («los resultados anteriores **no** garantizan…»).
- **Verificación de PP20** (`pp20-web-blindada/scripts/verify.py`): avisos requeridos presentes y frases prohibidas ausentes en EN y ES (10/10 en la demo).
- Un falso negativo es posible (frases nuevas, ironía, imágenes con texto). Por eso la aprobación humana es obligatoria.

## 4. Revisión humana antes de publicar (lista)
- [ ] El abogado confirmó la versión vigente de las reglas de su estado y si hay que presentar la web para revisión.
- [ ] Nombre del abogado responsable, estados de licencia y oficina principal correctos.
- [ ] Aviso de especialización / no especialización según el estado, con la redacción oficial.
- [ ] Revisor sin hallazgos en EN y ES (o cada hallazgo justificado por el abogado por escrito).
- [ ] Honorarios: si se mencionan, con las condiciones (por ejemplo, gastos aparte en contingencia).
- [ ] Testimonios, fotos y distinciones revisados.
- [ ] Copia archivada de la versión aprobada, con fecha.

## 5. Contratistas
No hay colegio de abogados, pero sí reglas que la plantilla respeta: número de licencia del estado visible cuando el estado lo exige en la publicidad (por ejemplo, Florida para contratistas con licencia), seguro declarado solo si existe, garantía con condiciones por escrito y nada de «garantizamos el mejor precio». Ver `negocio/plantillas/TEXTOS-CONTRATISTA.md`.

---

**English summary.** Not legal advice. Each state adopts its own version of ABA Model Rules 7.1–7.3 and some (Texas, Florida) have stricter filing and review procedures. The template enforces: no promised results (case results only inside a component that always prints the prior-results notice), a fixed “attorney advertising” label, mandatory responsible attorney + licensed states + office location, the “no attorney-client relationship” notice next to the form, no “expert/specialist” wording unless the state recognizes the specialization, no unverifiable comparisons, never “notario”, the same content in EN and ES, archived copies, and human-approved replies. Automatic checks help; the responsible attorney decides.
