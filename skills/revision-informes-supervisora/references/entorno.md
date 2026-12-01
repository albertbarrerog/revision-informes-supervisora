# Primera vez: entorno, carpeta de trabajo y perfil

Se hace una sola vez. Explícale en una línea cada paso antes de hacerlo y pide permiso en el modal antes de
instalar o crear cualquier cosa.

## 0. Aviso de datos personales (primero de todo)
Los expedientes traen datos personales de los contratistas y de terceros (cédulas, cuentas bancarias, RUT,
planillas, fotos y listados que pueden incluir menores; Ley 1581 de 2012). Al revisarlos con Claude, su
contenido se procesa en el servicio de IA. Explícaselo en dos frases y pregunta en el modal: "¿La entidad le
permite usar esta herramienta con estos documentos?" — Sí, continuar / Prefiero consultarlo antes. Si duda,
no sigas. Recomiéndale además una carpeta de trabajo **no sincronizada** con OneDrive/Drive (ahí queda su firma).

## Avisos de permiso de Claude Code
Cada vez que se corre un script, Claude Code le pedirá permiso ("¿permitir este comando?"). Explícale que
son los scripts de este skill (empiezan por `python "…\revision-informes-supervisora\scripts\…"` o
`powershell -ExecutionPolicy Bypass -File "…\scripts\…"`), que leen o crean copias, y que puede aprobarlos.
No cambies su configuración de permisos por tu cuenta.

## 1. Comprobar lo que hay (solo lectura)
```powershell
python --version
python -c "import docx, openpyxl, fitz, PIL, lxml; print('librerias ok')"
foreach ($app in 'Word.Application','Excel.Application') { "$app -> " + (Get-ItemProperty "Registry::HKEY_CLASSES_ROOT\$app\CurVer" -ErrorAction SilentlyContinue).'(default)' }
```
(Si Word o Excel salen vacíos, no están instalados para automatización.)

Lo mínimo necesario:
| Qué | Para qué | Si falta |
|---|---|---|
| Python 3.10 o superior | Leer y editar Word, Excel y PDF | `winget install -e --id Python.Python.3.12` (pedir permiso; después cerrar y abrir la terminal) |
| Librerías `python-docx openpyxl pymupdf pillow lxml` | Ídem | `python -m pip install --user python-docx openpyxl pymupdf pillow lxml` (pedir permiso) |
| Microsoft Word y Excel | Exportar a PDF y firmar el Excel 07 sin dañarlo | No se instala desde aquí: avisarle. Sin Office se puede revisar, pero no firmar ni exportar |

Pregunta en el modal: "Para trabajar necesito instalar X (tamaño aproximado, desde el sitio oficial). ¿Lo
instalo?" con opciones Instalar (Recomendado) / Lo instalo yo después / Cancelar. Si `winget` no existe,
indícale descargar Python desde python.org y marcar "Add python.exe to PATH".

Trampas de Windows:
- Si `python` abre la Microsoft Store o responde "Python was not found", Python **no** está instalado (es un
  atajo de Windows). Prueba también `py --version`: si `py` funciona, usa `py` en lugar de `python` en todos
  los comandos.
- Después de instalar Python, la sesión actual no lo ve: hay que **cerrar y volver a abrir Claude Code** (no
  basta la terminal). Díselo, y que al volver escriba lo mismo que antes para retomar.

## 2. Carpeta raíz de trabajo
Pregunta en el modal dónde quiere guardar todo (opciones: `C:\Supervision` (Recomendado: ruta corta y fuera de
la nube), `Documentos\Supervision`, otra ruta). Las rutas de Windows no pueden pasar de ~260 caracteres y los
nombres de los informes son largos: por eso la raíz debe ser corta y los nombres de carpeta de contratista
breves (`Ana Gomez - Cto 1234`, no el nombre completo). Crea:
```
<raíz>/
  _perfil/            perfil.json y firma.png
  TABLERO.md          estado de todos los contratistas
```
y guarda el puntero en `~/.claude/revision-informes-supervisora.json`:
```json
{"raiz": "C:\\Users\\<usuario>\\Documents\\Supervisión Informes"}
```

Cada contratista tendrá su carpeta, creada la primera vez que se revise un informe suyo:
```
<raíz>/<Contratista> - Cto <N>/
  ficha.md                   datos del contrato desde las fuentes + decisiones tomadas
  contrato/                  CDP, RP, clausulado, acta de inicio (y adición si la hay)
  informe <K>/
    1. recibido/             lo que mandó el contratista, intacto
    2. revision/             extracción, revision.json, hallazgos .docx, correo
    3. ajustes supervision/  copias corregidas por Claude con autorización
    4. firmado/              Word/Excel firmados + PDF finales
    revision 2/ …            si el contratista devuelve correcciones
```

## 3. Perfil de la supervisora
Pide los datos en el modal (o que los escriba en "Otro"). **La cédula y el cargo los dicta ella** (no los tomes
de un acta: alguna acta de inicio la trae con dígitos cambiados). El nombre debe quedar como aparece en la línea
de firma de los formatos (en los expedientes conocidos: nombre completo en mayúsculas). Guarda `<raíz>/_perfil/perfil.json`:
```json
{
  "nombre_firma": "NOMBRES APELLIDOS (como en la línea de firma)",
  "nombre_busqueda": "NOMBRES (las dos primeras palabras, para ubicar la línea de firma)",
  "cedula": "",
  "cargo": "Subsecretaria de Deporte y Recreación",
  "dependencia": "Secretaría de Desarrollo Social",
  "correo_contratos": "",
  "firma": "firma.png",
  "documentos_que_firma": ["01", "02", "04", "07"]
}
```

## 4. Su firma
- Pídele una foto o escaneo de su firma en fondo blanco (le dices la ruta del archivo en el modal, opción "Otro").
- Prepárala como PNG con fondo transparente, recortada al trazo:
```python
from PIL import Image
im = Image.open(r"ORIGEN").convert("RGBA")
datos = [(r, g, b, 0) if r > 200 and g > 200 and b > 200 else (r, g, b, 255) for r, g, b, a in im.getdata()]
im.putdata(datos); im = im.crop(im.getbbox()); im.save(r"<raíz>\_perfil\firma.png")
```
- Si la foto tiene el papel gris o sombras, el umbral 200 deja un recuadro: súbelo/bájalo (180–230) hasta que el
  fondo quede transparente y el trazo completo.
- Muéstrale el resultado (ábrelo con Read para verlo tú y descríbeselo; dile la ruta para que lo abra) y
  pregunta en el modal si quedó bien. Esa imagen es la **única** que se usa para firmar; nunca otra.
- La firma es un dato sensible: no la copies a ninguna otra carpeta fuera de `_perfil/` y `4. firmado/`.

## 5. Tablero inicial
Crea `TABLERO.md` con el encabezado de [seguimiento.md](seguimiento.md) §Tablero. Si ella quiere, pregúntale
la lista de sus contratistas (nombre, contrato, fechas) para llenarlo de una vez.
