# Firma de la supervisora y auditor independiente

## Antes de firmar (modal, en este orden)
1. Confirma que el veredicto es aprobar y que no quedan hallazgos CRÍTICOS ni ALTOS sin resolver.
2. Si ella va a cambiar algo del 02 (calificaciones, observaciones, recomendaciones, "¿desempeño a mejorar?"),
   pregúntale qué; hazlo sobre copias en `3. ajustes supervision/` (texto con `reemplazar.py`; una X de
   calificación que cambie de columna, en Word: si no se puede con seguridad, dile exactamente qué celda
   cambiar y espera a que lo haga ella) y pasa el auditor.
3. Muestra la lista de documentos a firmar — **01, 02, 04 y 07** (de `perfil.json`) — y pide el sí.
   La 05 Cuenta de Cobro no la firma ella.

## Firmar (sobre copias, nunca sobre `1. recibido/`)
Fuente de cada documento: la de la **última ronda** (`informe K/` o `informe K/revision N/`): su
`3. ajustes supervision/` si existe; si no, su `1. recibido/`. La salida va a `4. firmado/` de esa misma ronda.
```
python "<skill>/scripts/firmar_docx.py" "<fuente>/01_….docx" "<...>/4. firmado/01_….docx" --firma "<raíz>/_perfil/firma.png" --nombre "<nombre_busqueda>"
(ídem 02 y 04)
powershell -ExecutionPolicy Bypass -File "<skill>/scripts/firmar_xlsx.ps1" -Entrada "<fuente>/07_….xlsx" -Salida "<...>/4. firmado/07_….xlsx" -Firma "<raíz>/_perfil/firma.png"
```
- `firmar_docx.py` firma la **última** aparición del nombre (la línea de firmas). Si el documento tiene la firma
  en otra parte, revisa la salida JSON y ajusta.
- Exporta a PDF cada uno: `powershell -ExecutionPolicy Bypass -File "<skill>/scripts/exportar_pdf.ps1" -Archivo "<...>/4. firmado/01_….docx"`.
  Exporta también 05 (sin firmar por ella), 03 y los demás Word del expediente si ella devuelve el paquete
  completo en PDF.
- Mira la página de firmas de cada PDF: `renderizar.py <pdf> <dir> --buscar "<nombre_busqueda>"`. Si la firma
  tapa texto o queda lejos del nombre, repite con `--subir-cm` (1,0–2,0) o `--ancho-cm` (3,5–5); en Excel con
  `-AnchoPt`.

## Auditor independiente (obligatorio después de firmar o de cualquier ajuste)
Lanza un subagente (herramienta Agent; si se puede, con un modelo distinto, p. ej. `model: "sonnet"`) que **no
vea tu razonamiento**, con este encargo, reemplazando las rutas:

> Eres auditor de documentos. Compara versiones de un expediente de informe contractual y reporta si algo se
> dañó. No modifiques nada. Original: `<carpeta fuente>`. Modificado: `<carpeta 4. firmado o 3. ajustes>`.
> Scripts en `<skill>/scripts/`.
> 1. Para cada par de archivos con el mismo nombre ejecuta `python comparar.py ORIGINAL MODIFICADO`. Lo esperado:
>    <describe: "texto idéntico y una imagen más (la firma)" o "solo estos cambios: …">. Cualquier otra
>    diferencia es hallazgo.
> 2. Abre las páginas de firma de cada PDF de la carpeta modificada (`renderizar.py PDF DIR --buscar "<nombre>"`)
>    y mira: ¿la firma está sobre el nombre de la supervisora, no tapa texto, no está sobre la línea del
>    contratista, se ve completa? ¿El número de páginas es el mismo que en el original?
> 3. Comprueba que los PDF son de este contratista y contrato (`<nombre>`, `<N.º>`), que la fecha de firma es la
>    misma en todos y que ningún documento quedó sin exportar.
> 4. Confirma que la 05 Cuenta de Cobro no tiene la firma de la supervisora y que la carpeta `1. recibido` no
>    cambió (compara SHA-256 con el inventario `<...>/2. revision/extraccion/inventario.md`).
> Devuelve: veredicto (0 hallazgos / N hallazgos), y cada hallazgo con archivo, página y qué está mal.

Verifica cada hallazgo del auditor antes de actuar (puede haber falsas alarmas). Corrige los reales, vuelve a
pasar el auditor y solo con **0 hallazgos** entrégale a ella los PDF y el correo de aprobación.

## Después
- Los .docx/.xlsx firmados se quedan en su computador; al contratista solo van los PDF. Pregúntale en el modal
  si quiere borrar los editables firmados una vez revisados los PDF (Recomendado: conservarlos solo si los
  necesita para re-firmar).
- **Si SIIF o una dependencia devuelve un documento ya firmado** (p. ej. la fecha del acta): no se corrige el
  PDF. Se corrige el Word fuente (copia nueva en `3. ajustes supervision/` de la ronda), se vuelve a firmar, a
  exportar y a auditar, y se le envía el PDF nuevo indicando qué cambió.
- Actualiza `TABLERO.md`: estado "Aprobado y firmado", fecha, próximo paso "Contratista radica en SIIF; subir
  el Informe de Supervisión en SIIF cuando le llegue el trámite".
- Recuérdale que el **Informe de Supervisión lo sube ella en SIIF Web** en su paso del trámite (el PDF firmado
  está en `4. firmado/`).
