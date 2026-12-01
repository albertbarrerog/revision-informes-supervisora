# Checklist de revisión

Severidad:
- **CRÍTICO** — impide firmar; el informe se devuelve sí o sí (o SIIF/SECOP lo devolverían).
- **ALTO** — contradicción o soporte insuficiente que se ve en la primera lectura; corregir antes de firmar.
- **MEDIO** — debilidad que puede generar observación; corregir ahora o dejar compromiso para el próximo informe.
- **BAJO** — forma o detalle; opcional.

Recorre los bloques en orden. Cada punto que falle es un hallazgo con su evidencia (documento, página, texto).
Lo que sí está bien también se anota, para el apartado "lo que está bien".

## 1. Identidad del contrato (contra la ficha y las fuentes)
| # | Verificar | Dónde | Sev. |
|---|---|---|---|
| 1.1 | Nombre, cédula y lugar de expedición del contratista idénticos a RP/clausulado | 01, 02, 04, 05, 07 | CRÍTICO |
| 1.2 | Número de contrato (1234/2026 = 1234-2026 = Nº1234/2026: misma cosa; otro número no) | todos | CRÍTICO |
| 1.3 | Objeto literal, palabra por palabra, como en clausulado y RP | 01, 02, 04 | ALTO |
| 1.4 | Plazo, fecha de inicio y fecha de terminación como en el acta de inicio (o la minuta de adición) | 01, 02, 04 | ALTO |
| 1.5 | Valor total, valor del período; valor en letras = valor en números | 01, 02, 04, 05 | CRÍTICO |
| 1.6 | CDP y RP con número y fecha; rubro(s) y proyecto como en el RP | 01, 02, 04 | ALTO |
| 1.7 | Datos de la supervisora: nombre (compara sin tildes: "RAMIREZ" vs "RAMÍREZ" es solo BAJO), cédula **del perfil** (las actas de inicio a veces la traen mal), cargo ("Subsecretaria", no "Secretaria"), dependencia. Si nombra a otro supervisor (encargado), ver SKILL.md A1 | 01, 02, 04, 07 | ALTO |
| 1.8 | Alcances literales, completos, en el mismo orden y numeración del clausulado (sin "01, 02, 04, 04") | 01, 02 | ALTO |
| 1.9 | "Fecha del contrato" del 02 = fecha de suscripción (no la del acta de inicio) | 02 | BAJO |
| 1.10 | Rastros de otro contratista: nombres, cédulas, números de contrato, cuentas, actas o **imágenes ocultas** (p. ej. la firma de otra persona escondida en la plantilla) de otra persona. Las plantillas suelen ser el informe lleno de otro. Busca los nombres de los demás contratistas del TABLERO en los textos extraídos y mira las imágenes ocultas que señale el inventario | todos, incluidos encabezados y metadatos | CRÍTICO si se ve en el documento; ALTO si está oculto |

## 2. Período, numeración y montos
| # | Verificar | Sev. |
|---|---|---|
| 2.1 | Período correcto según el mapa de la ficha (`calculos.py periodos`), contiguo al anterior, igual en todos los documentos (en el 02 está en cuadros flotantes: míralo en el PDF) | CRÍTICO |
| 2.2a | "Informe N.º K de M" (si el formato lo trae) coherente con el mapa de períodos | MEDIO |
| 2.2 | N.º de acta = N.º de informe en **todas** sus formas: título, cuerpo ("Acta Parcial N.º 1"), cuenta de cobro, "se anexa Acta Parcial No. K" del 02. Ningún número del informe anterior | ALTO |
| 2.3 | Porcentaje de ejecución = acumulado pagado ÷ valor total (`calculos.py avance`), igual en 01, 02 (física = presupuestal) y concepto. Con adición: ver adicion.md | ALTO |
| 2.4 | Saldo por pagar = total − acumulado; balance del acta con todas las actas anteriores | ALTO |
| 2.5 | Valor del acta = valor de la cuenta de cobro = valor del período del 02 | CRÍTICO |
| 2.8 | Frases prerredactadas de aprobación ("AUTORIZA el pago", "se pudo constatar que desarrolló las actividades", "procede pago: SÍ") en 02 y 04: deben corresponder a lo que de verdad se aprueba; si hay alcances pendientes, son contradictorias | MEDIO |
| 2.6 | Último informe: "Acta Final" (o Parcial si así lo pide la supervisora), saldo $0, valor proporcional a los días | ALTO |
| 2.7 | Cuenta de cobro: número del cobro coherente, cuenta bancaria = certificación bancaria, titular = contratista. Ojo: algunos bancos anteponen el código de oficina al número (un prefijo de 4 dígitos de oficina antes de la cuenta) y el titular puede salir sin segundo nombre: eso no es error si el resto coincide; un número distinto sí lo es | CRÍTICO |

## 3. Fechas
| # | Verificar | Sev. |
|---|---|---|
| 3.1 | **Fecha de firma ≥ máx(fin del período, pago de la planilla SS) + 1 día** (`calculos.py fecha`). Aplica a 02, 04, 05 y a cualquier documento con fecha. SIIF y SECOP devuelven si no se cumple | CRÍTICO |
| 3.2 | Misma fecha de firma en todos los documentos; fecha en letras = fecha en números | ALTO |
| 3.3 | Toda evidencia es **del período** (fecha visible en la foto, acta o captura). Lo posterior al cierre va al informe siguiente; lo anterior no cuenta | ALTO |
| 3.4 | RUT generado hace menos de un mes respecto de la fecha de firma (SIIF lo exige) | ALTO |
| 3.4b | Certificación bancaria vigente; si su fecha de expedición es **posterior** a la fecha de firma del informe, es incoherente (pedir una de fecha anterior o preguntar a ella si lo acepta) | MEDIO |
| 3.5 | El informe se presenta dentro de los 5 días siguientes al mes (alerta, no bloqueo) | BAJO |

## 4. Seguridad social
| # | Verificar | Sev. |
|---|---|---|
| 4.1 | Planilla PILA del contratista correcto (cédula) y del mes que corresponde (por costumbre, el mes en que empieza el período; en el último informe pueden ir dos). Si hay duda de cuál, pregúntale a ella | CRÍTICO |
| 4.2 | Planilla pagada (fecha de pago visible) y número de planilla igual en 02, 04, 05 y la planilla | CRÍTICO |
| 4.3 | Aportes (`calculos.py ss`; el SMMLV por defecto es el de 2026: en otro año pásale `--smmlv` con el vigente): IBC 40 % del valor mensual con piso de 1 SMMLV; pensión 16 %, salud 12,5 %, ARL según nivel. Diferencias de cientos de pesos por redondeo PILA: aceptables. Pagó de menos: hallazgo | ALTO |
| 4.4 | Nivel de riesgo ARL de la planilla = el del contrato. Si la planilla se pagó con otro nivel, debe venir la planilla de corrección (tipo N) y citarse ambas | ALTO |
| 4.4b | Planillas con salud/pensión y ARL de meses distintos (ARL "mes anticipado"): que cubran el período y que el 02 cite la(s) correcta(s) | MEDIO |
| 4.5 | Formato 07: valor mensual, nivel de riesgo, declaración "SI/NO tengo otras relaciones contractuales" diligenciada. Las casillas amarillas del 07 (valor mensual, nivel de riesgo) son del formato oficial: **no** son pendientes | MEDIO |
| 4.7 | Declaraciones de la 05 (aportes, art. 383 E.T., "no responsable de IVA") citan el número de contrato correcto | ALTO |
| 4.6 | Tabla de pagos de SS del 02 con número, fecha y valor de la planilla de este período (no la del anterior) | ALTO |

## 5. Contenido, alcance por alcance (aquí manda el criterio de la supervisora)
Para cada alcance, abre la evidencia y responde:
1. ¿La actividad responde a lo que pide el alcance (no a otro)?
2. ¿Existe evidencia en el 03 y es lo que el título dice que es?
3. ¿La fecha de la evidencia está dentro del período?
4. ¿La evidencia demuestra **ejecución** y no solo intención o planeación?
5. ¿El contratista aparece en ella (asistencia, autoría, foto)? Un acta donde no figura no prueba su asistencia.

| # | Verificar | Sev. |
|---|---|---|
| 5.1 | Alcance **sin actividad ni evidencia** → preguntarle a ella en el modal: devolver o aceptar con NO APLICA | CRÍTICO si ella decide devolver |
| 5.2 | Texto resaltado en amarillo en los Word, "PENDIENTE", "pend.", "xxx", celdas vacías o "SIN REGISTRO" (no cuentan las casillas amarillas del formato Excel 07) | CRÍTICO |
| 5.3 | Actividad declarada sin soporte, o soporte que no dice lo que el texto afirma | ALTO |
| 5.4 | Misma evidencia usada en dos alcances (regla de la supervisión: una evidencia = un solo alcance), o repetida de un informe anterior (mismo SHA-256 en el inventario o la misma escena) | ALTO |
| 5.5 | Cifras que no cuadran (participantes, sesiones, totales) entre 01, 02, 03 y las planillas | ALTO |
| 5.6 | Registro (01) con los mismos títulos que el 03; "Soporte: ANEXO N (numerales…)" del 02 con los mismos números | MEDIO |
| 5.7 | Calificación coherente con la evidencia: SOBRESALIENTE = ejecutado y bien soportado; SATISFACTORIO = cumplido o en curso; A MEJORAR = soporte débil o incompleto. Si alguna es A MEJORAR o DEFICIENTE, "¿desempeño a mejorar?" = SÍ y hay recomendación | ALTO |
| 5.8 | Bloque poblacional (si el formato lo tiene): diligenciado con totales que cuadran (por edad = por etnia = por estrato = por zona) o "N/A" si ella lo aceptó; nunca en blanco | ALTO |
| 5.9 | Fotos en orden cronológico, legibles; actas legibles y con asistentes/firmas | MEDIO |
| 5.10 | Datos personales de terceros (teléfonos, direcciones, menores) en anexos que se publican en SECOP: sugerir versión tachada y autorizaciones de tratamiento de datos | MEDIO |
| 5.11 | El 02 no agrega hechos que no estén en el 01/03 | MEDIO |
| 5.12 | Las actividades no hablan de firmas de actas ni de trámites de firma de terceros (no es una actividad del contrato) | BAJO |

## 6. Integridad de los documentos
| # | Verificar | Sev. |
|---|---|---|
| 6.1 | Están los 9 documentos (13 en el primer pago) y cada uno es lo que dice (tipo real en el inventario) | CRÍTICO |
| 6.2 | Formato oficial sin filas/columnas agregadas o borradas; un solo bloque "Relacionar soportes" (no duplicado) | MEDIO |
| 6.3a | La firma del contratista está donde debe (01, 04, 05, 07). Si llegan sin ella, se le pide que firme antes de que ella firme (no impide revisar el contenido) | ALTO |
| 6.3b | La firma de la supervisora **no** debe venir puesta por el contratista: no se acepta una firma de ella pegada por otro | CRÍTICO |
| 6.4 | Errores de la plantilla municipal ("RÉGIMEN SIMPLIFICADO", typos de valores, encabezados) → preguntarle a ella qué hacer | según ella |
| 6.5 | Metadatos (autor, editor, fechas de creación y modificación del inventario): por sí solos no son error, pero un nombre de otro contratista o una fecha de modificación anterior al contrato indican plantilla reutilizada: revisa rastros (1.10) | BAJO |
| 6.6 | Páginas en blanco, tablas cortadas, imágenes que tapan texto (mira el PDF renderizado si lo hay) | BAJO |
| 6.7 | Primer pago: CDP, RP, minuta y acta de inicio presentes y del contrato correcto | CRÍTICO |

## Qué decir que no se revisó
Al final, lista con honestidad lo que no se pudo verificar (p. ej. "no se compararon uno a uno los 90 nombres
manuscritos de las planillas", "la planilla escaneada no permite leer la fecha de pago"). Va en el documento de
hallazgos como "Qué cubre y qué no cubre esta revisión".
