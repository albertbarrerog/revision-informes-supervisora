# El expediente de un informe mensual

Contratos de prestación de servicios (profesionales o de apoyo a la gestión) de la Alcaldía de Santa Rosa de
Cabal, Secretaría de Desarrollo Social → Subsecretaría de Deporte y Recreación. Todos los contratistas usan
**los mismos formatos oficiales**; el acta de inicio dice que se diligencian "sin modificación alguna a su
estructura" (se escribe dentro de las celdas; no se borran ni agregan filas o columnas).

## Documentos y firmas

| # | Documento | Lo redacta | Firma supervisora | Firma contratista |
|---|---|---|---|---|
| 01 | Informe de Actividades | Contratista (su voz) | **Sí** | Sí |
| 02 | Informe de Supervisión | Lo proyecta el contratista **en voz de la supervisora**; ella lo ajusta | **Sí** | No |
| 03 | Formato Anexos (evidencias) | Contratista | No | No |
| 04 | Acta Parcial N.º 0K (o Acta Final) | Contratista | **Sí** | Sí |
| 05 | Cuenta de Cobro | Contratista | **No** | Sí |
| 06 | Planilla de seguridad social (PILA) | Operador PILA | — | — |
| 07 | Verificación de Pago de Seguridad Social (Excel) | Contratista | **Sí** | Sí |
| 08 | RUT (generado hace menos de un mes) | DIAN | — | — |
| 09 | Certificación bancaria | Banco | — | — |
| Solo 1.er pago | CDP, RP, minuta/clausulado, acta de inicio | Entidad | ya firmados | ya firmados |

Nomenclatura habitual: `0N_<Documento>_<Nombre Contratista>_INF<K>.<ext>`.

## Cómo se conectan 01, 02 y 03 (lo más importante de la revisión)

Cada alcance (obligación de la cláusula primera) aparece en tres documentos con el **mismo número**:
- **03 Anexos** — "ANEXO N" con las pruebas del alcance N, tituladas "Anexo N.1 – …", "Anexo N.2 – …".
- **01 Actividades**, tabla "Desarrollo del contrato", fila N: alcance literal (no se cambia) · actividad
  desarrollada (qué se hizo, con fechas, en pasado) · registro ("ANEXO N" y la lista de sus títulos) ·
  observaciones.
- **02 Supervisión**, tabla "Grado de cumplimiento de las obligaciones", fila N: una X en una sola columna
  (DEFICIENTE · A MEJORAR · SATISFACTORIO · SOBRESALIENTE · NO APLICA) y una observación en tercera persona que
  termina con **"Soporte: ANEXO N (numerales N.1 y N.2)."**; más el cuadro "Relacionar soportes del informe"
  con una línea por prueba.

Los tres tienen que decir lo mismo: mismo número de alcance, mismos títulos de anexo, mismas fechas.

Bloques del 02 que también se revisan: período (cuadros flotantes de fecha), "¿se reporta algún desempeño
deficiente o a mejorar?" (debe ser SÍ si alguna calificación es A MEJORAR o DEFICIENTE), porcentaje de
ejecución física y presupuestal, datos del supervisor y del contrato, concepto general y recomendaciones, tabla
de pagos de seguridad social (número de planilla, fecha de pago, valor), "procede pago", acta anexada y fecha
de firma.

## Voz de cada documento
- **01:** voz del contratista, impersonal y en pasado ("Se realizó…", "Se asistió…"), anclada a evidencia.
- **02:** voz de la supervisión, tercera persona, verbos de constatación: "Se verificó / Se comprobó / Se
  constató". No agrega hechos que no estén en el 01 y el 03.
- Un alcance sin actividad no se infla. Si se acepta, la fórmula es del estilo "Durante el período, la
  supervisión no requirió actividades de …" (no "no se realizaron por…", que suena a incumplimiento).

## El trámite completo (para ubicar cada revisión)
1. El contratista arma el expediente y lo envía por correo a la supervisora con un enlace de Drive (Word/Excel
   editables + PDF de terceros).
2. **Supervisora:** revisa; devuelve con correcciones o, si está bien, edita lo que haga falta, **firma 01, 02,
   04 y 07** y devuelve por correo. **Esa respuesta firmada es la versión oficial.**
3. Contratista: radica en **SIIF Web** cada documento como PDF individual, en este orden: CDP*, RP*, minuta*,
   cuenta de cobro, certificación bancaria, planilla SS, RUT, verificación SS, acta parcial/final, acta de
   inicio* (*solo primer pago). Actividades, Anexos y Supervisión **no** los sube el contratista.
   Con adición de presupuesto, el mismo mes se radica dos veces (una por cada RP).
4. **Supervisora:** sube el **Informe de Supervisión** en SIIF en su paso del trámite.
5. Dependencias de la Alcaldía revisan (Orden de Pago, cargue SIA Observa). Si devuelven algo, se corrige y lo
   corregido reemplaza a lo anterior.
6. Tesorería paga el neto (cuenta de cobro menos retenciones, ~5,5 %).
7. Contratista: registra la factura en **SECOP II** con un ZIP de **solo 6 documentos vigentes** (ver
   seguimiento.md §ZIP de SECOP). La supervisora revisa lo publicado.

Devoluciones reales que ya ocurrieron (para no repetirlas):
- SIIF: "corregir la fecha en que se firma esta acta, es inferior al periodo que se está cobrando".
- SECOP: "Corregir la fecha en que se elaboró/firmó este documento, no puede ser inferior a la fecha de pago de s.s".
- Supervisora: "no podemos dejar ningún alcance sin actividad desarrollada".
- Supervisora: ZIP de SECOP rechazado por llevar documentos de más.
- Un correo de aprobación salió con el RP de otro contratista adjunto: revisa los adjuntos antes de enviar.
