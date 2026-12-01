# Revisión de informes — supervisora

Skill de Claude Code para revisar los informes mensuales de los contratistas de prestación de servicios
(Informe de Actividades, Informe de Supervisión, Anexos, Acta Parcial, Cuenta de Cobro, Verificación de
Seguridad Social y soportes) con criterio de supervisión.

Claude lee todos los documentos, cruza los datos con el contrato, le muestra lo que está mal y lo que está bien,
le deja listo el correo de devolución o de aprobación y, cuando usted lo aprueba, pega su firma en los documentos
que le corresponden y revisa que nada se haya dañado. **No envía, no firma y no instala nada sin preguntarle.**

## Instalar (una sola vez)

**Paso 1.** Abra Claude Code. Copie este mensaje completo, péguelo en el chat y presione **Enter**:

```
Instala el plugin revision-informes-supervisora ejecutando estos dos comandos en la terminal, uno después del otro, y dime si salió bien:
claude plugin marketplace add albertbarrerog/revision-informes-supervisora
claude plugin install revision-informes-supervisora@revision-informes-supervisora
```

**Paso 2.** Claude le pedirá permiso para ejecutar cada comando: elija **Sí / Permitir**. Espere a que le confirme
que el plugin quedó instalado.

**Paso 3.** Cierre Claude Code por completo y vuelva a abrirlo.

**Paso 4. Comprobar que quedó instalado.** En un chat nuevo escriba solo `/revision` (sin presionar Enter).
Debe aparecer en la lista **revision-informes-supervisora**. Si aparece, quedó instalado.

## Usar

Cada vez que llegue un informe, en un chat nuevo:
1. Escriba `/revision`, elija **revision-informes-supervisora** de la lista y, en la misma línea, escriba lo
   que necesita. Ejemplo: `/revision-informes-supervisora:revision-informes-supervisora revisa el informe de Ana Gómez`.
2. Presione Enter.

(También funciona escribir solo «Revisa el informe de …» sin el comando, pero con el comando se asegura de
que Claude use el método completo.)

## Actualizar (cuando le avisen que hay una versión nueva)

Pegue en Claude Code:

```
Actualiza el plugin revision-informes-supervisora ejecutando en la terminal:
claude plugin marketplace update revision-informes-supervisora
claude plugin update revision-informes-supervisora@revision-informes-supervisora
```

Después cierre y vuelva a abrir Claude Code.

## Qué pasa al usarlo

1. Antes, descargue a su computador la carpeta de Drive que le mandó el contratista.
2. La primera vez, Claude le hará unas preguntas en ventanas con opciones: si hace falta instalar algún programa
   (le pide permiso), en qué carpeta guardar las revisiones, sus datos tal como aparecen en la línea de firma y
   una foto o escaneo de su firma en fondo blanco (se guarda solo en su computador).
3. Al terminar la revisión le pregunta qué quiere recibir: un documento Word con los hallazgos, el texto del
   correo listo para copiar o un borrador en su Gmail.

Otras cosas que puede pedirle:
- «El contratista mandó las correcciones del informe de …»
- «Revisa el ZIP que va a subir a SECOP …»
- «¿Cómo van mis contratistas?»

## Requisitos
- Windows con Microsoft Word y Excel.
- Claude Code.
- Python (si no lo tiene, Claude le pide permiso y lo instala).

## Privacidad
Este repositorio solo contiene el método. Sus documentos, sus datos y su firma se quedan en su computador.
