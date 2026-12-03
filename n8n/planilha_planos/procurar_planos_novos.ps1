# Procura PDFs de plano que o PCP salvou na pasta dos planos (qualquer subpasta, qualquer nome)
# e que ainda nao estao no registro. Responde ao n8n uma lista JSON de caminhos.
# Conta a data em que o arquivo CHEGOU na pasta (criado ou alterado, o que for mais novo):
# um PDF copiado de outro lugar guarda a data antiga de alteracao, mas ganha data de criacao nova.
param([Parameter(Mandatory)] [string] $Config)
$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$cfg = Get-Content -LiteralPath $Config -Raw -Encoding UTF8 | ConvertFrom-Json
$pasta    = $cfg.pasta_planos -replace '/', '\'
$registro = $cfg.registro -replace '/', '\'
$desde    = [datetime]::ParseExact($cfg.desde, 'yyyy-MM-dd HH:mm', $null)

$feitos = @{}
if (Test-Path -LiteralPath $registro) {
    foreach ($l in [IO.File]::ReadAllLines($registro)) {
        $partes = $l -split ';'
        if ($partes.Count -ge 2) { $feitos[$partes[1].ToUpper()] = $true }
    }
}

$novos = Get-ChildItem -LiteralPath $pasta -Recurse -File -Filter '*.pdf' -ErrorAction SilentlyContinue |
    Where-Object {
        $chegou = if ($_.CreationTime -gt $_.LastWriteTime) { $_.CreationTime } else { $_.LastWriteTime }
        $chegou -ge $desde -and -not $feitos[($_.FullName -replace '\\', '/').ToUpper()] -and
        # arquivo ainda sendo copiado: espera a proxima rodada
        $_.LastWriteTime -lt (Get-Date).AddSeconds(-20)
    } |
    Sort-Object CreationTime |
    Select-Object -First 40

ConvertTo-Json -Compress @($novos | ForEach-Object { @{ caminho = ($_.FullName -replace '\\', '/') } })
