# Lista as linhas de plano (colunas A,B,C,D,E,G,J e quais celulas estao amarelas) de uma aba, so leitura.
# Uso: powershell -File ler_aba.ps1 -Planilha x.xlsx -Aba "12 - Dezembro 2026"
param([string]$Planilha, [string]$Aba)
$ErrorActionPreference = 'Stop'
$excel = New-Object -ComObject Excel.Application
$excel.DisplayAlerts = $false
try {
    $livro = $excel.Workbooks.Open((Resolve-Path -LiteralPath $Planilha).Path, 0, $true)
    $ws = $livro.Worksheets.Item($Aba)
    $ultima = $ws.Cells.Item($ws.Rows.Count, 2).End(-4162).Row
    "ultima linha com bobina: $ultima"
    for ($r = 2; $r -le $ultima; $r++) {
        $c = $ws.Cells
        $amarelas = @(); foreach ($k in 2, 4, 5) { if ($c.Item($r, $k).Interior.Color -eq 65535) { $amarelas += $k } }
        ('{0,3} | {1} | {2} | {3} | {4} | {5} | {6} | {7} | amarelo: {8}' -f $r, $c.Item($r, 1).Text, $c.Item($r, 2).Text,
            $c.Item($r, 3).Text, $c.Item($r, 4).Text, $c.Item($r, 5).Text, $c.Item($r, 7).Text, $c.Item($r, 10).Text, ($amarelas -join ','))
    }
    $livro.Close($false)
} finally { $excel.Quit(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($excel) }
