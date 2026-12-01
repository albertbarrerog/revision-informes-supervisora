# Revisión de informes — supervisora

Skill de Claude Code para revisar los informes mensuales de los contratistas de prestación de servicios
(Informe de Actividades, Informe de Supervisión, Anexos, Acta Parcial, Cuenta de Cobro, Verificación de
Seguridad Social y soportes) con criterio de supervisión.

Claude lee todos los documentos, cruza los datos con el contrato, le muestra lo que está mal y lo que está bien,
le deja listo el correo de devolución o de aprobación y, cuando usted lo aprueba, pega su firma en los documentos
que le corresponden y revisa que nada se haya dañado. **No envía, no firma y no instala nada sin preguntarle.**

## Instalar (una sola vez)

Abra Claude Code y escriba estas dos líneas, una por una:

```
/plugin marketplace add albertbarrerog/revision-informes-supervisora
```

```
/plugin install revision-informes-supervisora@revision-informes-supervisora
```

Cierre Claude Code y vuelva a abrirlo. Listo.

> También puede pegarle a Claude este mensaje: *«Instala el plugin de
> https://github.com/albertbarrerog/revision-informes-supervisora»* y él lo hace.

## Actualizar (cuando le avisen que hay una versión nueva)

```
/plugin marketplace update revision-informes-supervisora
```

## Usar

1. Descargue la carpeta de Drive que le mandó el contratista.
2. En Claude Code escriba: **«Revisa el informe de <nombre del contratista>»**.
3. La primera vez, Claude le hará unas preguntas en ventanas con opciones: si hace falta instalar algún programa
   (le pide permiso), en qué carpeta guardar las revisiones, sus datos tal como aparecen en la línea de firma y
   una foto o escaneo de su firma en fondo blanco (se guarda solo en su computador).
4. Al terminar la revisión le pregunta qué quiere recibir: un documento Word con los hallazgos, el texto del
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
