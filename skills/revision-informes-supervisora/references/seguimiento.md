# Re-revisión, ZIP de SECOP II y tablero

## B. Re-revisión (el contratista devolvió el informe corregido)
1. Copia lo nuevo a `informe <K>/revision 2/1. recibido/` (luego `revision 3/` …). Cada ronda tiene sus
   propias `1. recibido/`, `2. revision/`, `3. ajustes supervision/` y `4. firmado/`. No borres la ronda anterior.
2. `extraer.py` sobre la nueva carpeta.
3. Toma la lista de hallazgos pedidos (el `2. revision/revision.json` de la ronda anterior: `informe <K>/` para
   la primera, `revision N-1/` para las siguientes) y verifica **uno por
   uno** si quedó resuelto: resuelto / parcialmente / no resuelto, con la evidencia.
4. Compara cada documento con su versión anterior (`comparar.py ANTERIOR NUEVO`) para detectar **cambios que
   no se pidieron** (y que pueden haber dañado algo: otra fecha, un alcance borrado, una cifra distinta).
   Revisa esos cambios con la checklist completa.
5. Vuelve a correr las verificaciones objetivas de la checklist (bloques 1–4 y 6): son baratas y atrapan
   errores nuevos.
6. Presenta: tabla hallazgo → estado; cambios no pedidos; nuevo veredicto. Sigue como en A5 (entregables,
   ajustes de la supervisión con permiso, firma).

## D. Revisión del ZIP de SECOP II
Después del pago, el contratista registra la factura en SECOP II con un ZIP. Ella lo revisa (ya rechazó uno por
llevar documentos de más). Pídele el ZIP (o la carpeta) y verifica:

| # | Debe contener (solo estos 6, en PDF) | De dónde debe salir |
|---|---|---|
| 01 | Acta parcial (o final) | La de SIIF (vigente, con las correcciones de SIIF si las hubo) |
| 02 | Informe de supervisión | El que ella subió a SIIF |
| 03 | Informe de actividades | La versión firmada que ella devolvió |
| 04 | Anexos | La versión de su aprobación |
| 05 | Un PDF unido: cuenta de cobro + planilla SS + verificación SS (base de liquidación) | SIIF, en ese orden |
| 06 | Orden de pago | SIIF |

No van: certificación bancaria, RUT, cargue SIA Observa, CDP, RP, contrato ni acta de inicio.
Verifica además: que son de este contratista y este informe; que el acta y la supervisión llevan **su firma**
(compárala visualmente con su `firma.png`: si no es su firma o falta, CRÍTICO); que son las versiones
vigentes (si ella tiene en `4. firmado/` una versión distinta, compara con `comparar.py`); y los campos del
registro de factura si ella los comparte (número de factura = número del pago, fechas de emisión y
vencimiento = inicio y fin del período, valor total = cuenta de cobro, valor neto = lo recibido).
Entregable: correo corto de "conforme" o de lo que debe corregir (modal: qué formato quiere).

## E. Tablero de seguimiento
`<raíz>/TABLERO.md`, una fila por contratista, actualizada al cerrar cada flujo:

```markdown
# Tablero de informes — actualizado AAAA-MM-DD

| Contratista | Contrato | Vigencia | Adición | Informe actual | Período | Estado | Última acción | Próximo paso |
|---|---|---|---|---|---|---|---|---|
| Nombre Apellido | 1234/2026 | 06-10 → 20-12-2026 | No | 2 de 3 | 06-11 → 05-12 | Devuelto (5 ajustes) | 2026-12-08 correo de devolución | Esperar correcciones |
```
Estados: Recibido · En revisión · Devuelto (N ajustes) · Corregido, en re-revisión · Aprobado y firmado ·
Radicado en SIIF · Supervisión subida a SIIF · Pagado · ZIP SECOP revisado · Cerrado.

Debajo, una sección "Historial" con una línea por evento (fecha · contratista · qué pasó). Cuando ella pregunte
"¿cómo van mis contratistas?", resume: pendientes de su acción primero (revisar, firmar, subir a SIIF, revisar
ZIP), luego lo que espera del contratista, y avisa de informes atrasados (más de 5 días después del cierre del
período sin recibirse) y de contratos que terminan en los próximos 15 días (sus últimos informes pueden ser
acta final).
