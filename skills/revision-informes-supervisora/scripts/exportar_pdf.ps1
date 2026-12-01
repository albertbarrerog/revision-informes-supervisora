# Exporta un .docx o .xlsx a PDF con Microsoft Word / Excel instalados (automatización COM).
# Uso:  powershell -ExecutionPolicy Bypass -File exportar_pdf.ps1 -Archivo "C:\ruta\doc.docx" [-Salida "C:\ruta\doc.pdf"]
# No modifica el archivo de origen. Escribe el PDF junto al original si no se da -Salida.
param(
    [Parameter(Mandatory = $true)][string]$Archivo,
    [string]$Salida
)
$ErrorActionPreference = 'Stop'
$origen = (Resolve-Path -LiteralPath $Archivo).Path
if (-not $Salida) { $Salida = [IO.Path]::ChangeExtension($origen, '.pdf') }
$Salida = [IO.Path]::GetFullPath($Salida)
$ext = [IO.Path]::GetExtension($origen).ToLower()

if ($ext -eq '.docx' -or $ext -eq '.doc') {
    $app = New-Object -ComObject Word.Application
    $app.Visible = $false
    $app.DisplayAlerts = 0
    try {
        $doc = $app.Documents.Open($origen, $false, $true)   # ConfirmConversions, ReadOnly
        $doc.ExportAsFixedFormat($Salida, 17)                 # 17 = wdExportFormatPDF
    } finally {
        if ($doc) { try { $doc.Close(0) } catch {} }
        $app.Quit()
    }
} elseif ($ext -eq '.xlsx' -or $ext -eq '.xls') {
    $app = New-Object -ComObject Excel.Application
    $app.Visible = $false
    $app.DisplayAlerts = $false
    try {
        $libro = $app.Workbooks.Open($origen, 0, $true)       # UpdateLinks, ReadOnly
        $libro.ExportAsFixedFormat(0, $Salida)                 # 0 = xlTypePDF
    } finally {
        if ($libro) { try { $libro.Close($false) } catch {} }
        $app.Quit()
    }
} else {
    throw "Formato no soportado: $ext (solo .docx/.doc/.xlsx/.xls)"
}
Write-Output "PDF: $Salida"
