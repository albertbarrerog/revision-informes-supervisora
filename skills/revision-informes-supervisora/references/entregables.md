# Entregables de la revisión

Primero pregunta en el modal (selección múltiple) cuáles quiere esta vez:
- **Documento Word de hallazgos** (Recomendado cuando hay devolución): para su archivo y, si quiere, adjuntarlo.
- **Borrador de correo** listo para copiar y pegar (`2. revision/correo.txt`).
- **Borrador en Gmail**: solo si esta sesión tiene herramientas de Gmail conectadas (busca una herramienta
  para crear borradores). Se crea como **borrador**, nunca se envía. Si no hay conector, díselo y entrega el texto.

## 1. Documento Word de hallazgos
Escribe `2. revision/revision.json` con la estructura que documenta `scripts/hallazgos_docx.py` y genera:
```
python "<skill>/scripts/hallazgos_docx.py" "<...>/2. revision/revision.json" "<...>/2. revision/Revisión Informe K - <Contratista>.docx"
```
Contenido, en este orden:
1. Ficha: contratista y cédula, contrato, informe y período, acta y valor, versión revisada (fecha de llegada),
   fuentes cruzadas, fecha de la revisión.
2. Concepto: veredicto en mayúsculas + por qué, en 3–5 frases, empezando por lo que impide firmar.
3. Lo que está bien (no tocar): datos, aritmética, SS, fechas, alcances bien soportados.
4. Matriz de hallazgos ordenada por severidad, cada uno con evidencia concreta (documento, página, texto
   citado), lo que se solicita y quién lo corrige.
5. Lectura alcance por alcance: calificación del 02, calificación sugerida, observación sugerida en voz de la
   supervisión terminando en "Soporte: ANEXO N (numerales…)".
6. Recomendaciones sugeridas para el punto de recomendaciones del 02 (concretas, para el próximo período,
   en tono neutro, sin declarar incumplimiento).
7. Qué cubre y qué no cubre la revisión.
Ábrelo después con `renderizar.py` (expórtalo antes con `exportar_pdf.ps1`) y míralo: tablas legibles, sin
páginas vacías.

## 2. Correo de devolución (cuando hay ajustes del contratista)
Sobrio, en primera persona de ella, sin jerga técnica ni nombres de reglas internas. Plantilla:

```
Asunto: Informe N.º K – Contrato N.º <N>/<año> – Ajustes solicitados

Buen día, <Nombre del contratista>.

Revisé el Informe N.º K del contrato N.º <N>/<año>, correspondiente al período del <fecha> al <fecha>.
Antes de firmarlo es necesario realizar los siguientes ajustes:

Documentos que deben corregirse
1. <Documento> – <qué corregir, concreto y verificable>. <Dónde: página/fila/alcance>.
2. …

Soportes que hacen falta
3. Alcance N: <qué evidencia falta y de qué fecha debe ser>.

<Solo si aplica:> Para el próximo informe, tenga en cuenta: <recomendación>.

Por favor realice los ajustes en los archivos Word/Excel (no en PDF), conserve el mismo nombre de cada archivo
y envíelos de nuevo en la misma carpeta de Drive. Recuerde que todo cambio en el Informe de Actividades debe
reflejarse también en el Formato de Anexos y en el Informe de Supervisión.

Quedo atenta.

<nombre_firma>
<cargo>
<dependencia>
```
Reglas: un punto por corrección; primero lo crítico; cada punto dice qué y dónde; no se pegan los ids internos
(C1, A2) ni la palabra "hallazgo"; nada de lo que ella decidió dejar pasar aparece. Los ajustes que hizo la
supervisión por su cuenta no se le piden al contratista, pero **siempre se le informan** al final ("Ajusté
directamente: …"), para que trabaje sobre esas versiones.

## 3. Correo de aprobación (con documentos firmados)
```
Asunto: Informe N.º K – Contrato N.º <N>/<año> – Aprobado y firmado

Buen día, <Nombre del contratista>.

Revisé el Informe N.º K del contrato N.º <N>/<año> (período del <fecha> al <fecha>) y lo apruebo. Adjunto los
documentos firmados en PDF:
- Informe de Actividades
- Informe de Supervisión
- Acta Parcial N.º 0K
- Verificación de Pago de Seguridad Social

<Si ella ajustó algo:> Realicé los siguientes ajustes antes de firmar: <lista corta>. Use estas versiones para
la radicación.

Con estos documentos puede continuar con la radicación en SIIF Web. Recuerde que, después del pago, a SECOP II
se suben únicamente los documentos vigentes (acta, informe de supervisión, informe de actividades, anexos,
cuenta de cobro con seguridad social y orden de pago).

Quedo atenta.

<firma de texto>
```
La línea "Realicé los siguientes ajustes…" es **obligatoria** si la supervisión cambió algo.
Antes de entregar el correo: comprueba que los adjuntos listados existen en `4. firmado/`, son **PDF** (nunca
el .docx o .xlsx con su firma), son de **este** contratista (nombre y número de contrato en el texto del PDF)
y son las versiones auditadas.

## 4. Borrador en Gmail
Destinatario: el correo del contratista si ella lo da (pregúntalo en el modal; nunca lo deduzcas de un
documento). Asunto y cuerpo de las plantillas. Adjuntos: solo si la herramienta lo permite; si no, dile qué
archivos adjuntar a mano y dónde están. Confirma en el modal antes de crear el borrador.

## Vocabulario
- Sí: "hallazgos sugeridos", "se sugiere", "se solicita", "se verificó", "observación".
- No (en boca de Claude): "aprobado", "conforme", "verificado por Claude", "certifico".
- Nunca: "incumplimiento" en un correo de devolución si ella no lo decidió; "no se realizó por falta de…" en
  el 02 (efecto jurídico): use "la supervisión no requirió…".
