# Pega la imagen de la firma de la supervisora en el formato 07 (Verificación Pago Seguridad Social, Excel).
# Usa Excel instalado (COM) para no perder las imágenes que ya tiene el libro (p. ej. la firma del contratista).
#
# Uso:
#   powershell -ExecutionPolicy Bypass -File firmar_xlsx.ps1 -Entrada "07_....xlsx" -Salida "firmado\07_....xlsx" `
#       -Firma "C:\...\firma.png" [-Rotulo "FIRMA SUPERVISOR"] [-AnchoPt 120]
#
# Busca la celda con el rótulo (por defecto "FIRMA SUPERVISOR"). La firma se coloca encima de la celda que está
# justo arriba del rótulo (donde va el nombre), sin mover celdas. No modifica la entrada: guarda una copia en -Salida.
param(
    [Parameter(Mandatory = $true)][string]$Entrada,
    [Parameter(Mandatory = $true)][string]$Salida,
    [Parameter(Mandatory = $true)][string]$Firma,
    [string]$Rotulo = 'FIRMA SUPERVISOR',
    [double]$AnchoPt = 120
)
$ErrorActionPreference = 'Stop'
$origen = (Resolve-Path -LiteralPath $Entrada).Path
$imagen = (Resolve-Path -LiteralPath $Firma).Path
$Salida = [IO.Path]::GetFullPath($Salida)
if ($origen -eq $Salida) { throw 'La salida no puede ser el mismo archivo de entrada.' }
New-Item -ItemType Directory -Force -Path ([IO.Path]::GetDirectoryName($Salida)) | Out-Null

$app = New-Object -ComObject Excel.Application
$app.Visible = $false
$app.DisplayAlerts = $false
try {
    $libro = $app.Workbooks.Open($origen, 0, $true)
    $encontrada = $null
    foreach ($hoja in $libro.Worksheets) {
        $celda = $hoja.UsedRange.Find($Rotulo)
        if ($celda) { $encontrada = $celda; break }
    }
    if (-not $encontrada) { throw "No se encontró la celda «$Rotulo» en ninguna hoja." }
    $hoja = $encontrada.Worksheet
    $nombre = $hoja.Cells($encontrada.Row - 1, $encontrada.Column)
    $forma = $hoja.Shapes.AddPicture($imagen, $false, $true, $nombre.Left, $nombre.Top, -1, -1)
    $forma.LockAspectRatio = -1
    $forma.Width = $AnchoPt
    $forma.Top = [Math]::Max(0, $nombre.Top - $forma.Height + ($nombre.Height / 2))
    $forma.Placement = 2   # xlMove: se mueve con las celdas, no cambia de tamaño
    $mensaje = "OK: firma en la hoja '$($hoja.Name)', fila $($nombre.Row), columna $($nombre.Column) ($($nombre.Text))"
    $libro.SaveAs($Salida, 51)   # 51 = xlOpenXMLWorkbook (.xlsx)
    Write-Output $mensaje
} finally {
    if ($libro) { try { $libro.Close($false) } catch {} }
    $app.Quit()
    [void][Runtime.InteropServices.Marshal]::ReleaseComObject($app)
}
