# Informes de contratos con adición y prórroga

Un contrato adicionado y prorrogado cambia la forma del informe desde el período en que entra la adición.
**Siempre que haya adición (o duda), pregúntale en el modal** cómo quiere tratar este informe antes de
verificar porcentajes y balance: los criterios no han sido iguales en todos los contratos.

## Fuentes que mandan
- **La minuta de "Adición y Prórroga N.º X"**: valor adicionado, prórroga, nueva fecha de terminación, plazo
  total, valor total. **El plazo y el valor salen de la minuta**, no del CDP.
- **El RP de la adición**: número, fecha, rubro y proyecto.
- Trampas conocidas: el CDP de la adición es un techo (puede ser mayor que lo adicionado); el "BP / Certificado
  de conveniencia e intención de pago" no es el RP y no va en la imputación; la fecha de terminación puede
  diferir entre la minuta, SECOP y lo que indicó la supervisora → preguntarle cuál rige.

Sin la minuta y el RP de la adición en la carpeta del contrato, no se puede verificar: es hallazgo (pedirlos).

## Cómo se ha resuelto (patrón vigente en la Subsecretaría, contratos 2026)
1. **El período que iba a ser el cierre corto se extiende a mes cumplido**, y el residuo se cobra en un
   informe final adicional (días × valor diario).
2. **Una sola acta parcial y una sola cuenta de cobro** por el valor del mes; en SIIF Web van **dos
   radicados**, uno por cada RP.
3. **El balance del acta desglosa el reparto por RP**, en dos renglones:
   `VALOR ACTA PARCIAL N°K RP INICIAL <n°>` y `VALOR ACTA PARCIAL N°K RP ADICIÓN <n°>`.
4. **Porcentaje = acumulado pagado ÷ valor total con la adición**, igual en todos los campos (física =
   presupuestal). Los porcentajes de los informes ya radicados **no se recalculan**.
   Ejemplo: actas de 2.000.000 × 3 = 6.000.000 sobre un total con adición de 7.500.000 → 80,00 %.
5. Filas de la tabla del acta y del 02 que cambian: DURACIÓN ("Inicial · Prórroga · Total"),
   INICIACIÓN-FINALIZACIÓN ("Iniciación · Finalización proyectada · Finalización definitiva"), IMPUTACIÓN
   PRESUPUESTAL INICIAL e IMPUTACIÓN PRESUPUESTAL ADICIÓN, VALOR INICIAL / VALOR ADICIÓN / VALOR TOTAL; en el 02,
   los campos ADICIÓN y PRÓRROGA dejan de ser "N/A".

Hubo un contrato anterior (2026) donde el porcentaje se calculó distinto (100 % ÷ número de actas). Por eso
**no asumas**: pregúntale cuál criterio aplica a este contrato y guárdalo en su ficha.

## Preguntas para el modal (una por una, solo las que no estén ya en la ficha)
1. "¿Este informe ya está dentro de la adición?" — Sí, desde este período / No, todavía es del valor inicial /
   No estoy segura (revisar la minuta).
2. "¿Qué fecha de terminación rige?" — la de la minuta / la que usted indicó / otra.
3. "¿Cómo se calcula el porcentaje?" — acumulado ÷ valor total con adición (Recomendado) / otro criterio.
4. "¿El acta debe desglosar el valor por RP?" — Sí, dos renglones (Recomendado) / No.

## Qué verificar adicionalmente
| Verificar | Sev. |
|---|---|
| Datos de la adición (valor, prórroga, nueva terminación, CDP/RP/rubro de la adición) iguales a minuta y RP en 01, 02, 04 | ALTO |
| Valor total = valor inicial + adición, en números y en letras | CRÍTICO |
| Reparto por RP suma el valor del acta y cada parte cabe en el saldo de su RP | ALTO |
| Porcentaje según el criterio elegido, igual en todos los campos | ALTO |
| Mapa de períodos recalculado con la nueva terminación (`calculos.py periodos`) | ALTO |
| ARL con novedad de prórroga que cubra el nuevo plazo | MEDIO |
| Sin adición, que no aparezcan restos de una plantilla con adición (y al revés) | ALTO |
