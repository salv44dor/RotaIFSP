
$ErrorActionPreference = "Stop"

$root = $PSScriptRoot
$python = Join-Path $root "runtime\python\python.exe"
$manage = Join-Path $root "manage.py"
$envFile = Join-Path $root ".env"
$logs = Join-Path $root "logs"
$pidFile = Join-Path $logs "rota.pid"

if (!(Test-Path $python)) {
    throw "Python portátil não encontrado."
}

if (!(Test-Path $manage)) {
    throw "manage.py não encontrado."
}

if (!(Test-Path $envFile)) {
    throw "Arquivo .env não encontrado."
}

New-Item -ItemType Directory -Force -Path $logs | Out-Null

if (Test-Path $pidFile) {
    $oldPid = Get-Content $pidFile
    $oldProcess = Get-Process -Id $oldPid -ErrorAction SilentlyContinue

    if ($oldProcess) {
        throw "ROTA aparentemente já está em execução."
    }

    Remove-Item $pidFile
}

$outLog = Join-Path $logs "server.log"
$errLog = Join-Path $logs "server-error.log"

Remove-Item $outLog, $errLog -Force -ErrorAction SilentlyContinue

Write-Host "Iniciando ROTA IFSP..."

$process = Start-Process `
    -FilePath $python `
    -ArgumentList @(
        "-s",
        "`"$manage`"",
        "runserver",
        "127.0.0.1:8000",
        "--noreload"
    ) `
    -WorkingDirectory $root `
    -RedirectStandardOutput $outLog `
    -RedirectStandardError $errLog `
    -PassThru

Set-Content $pidFile $process.Id

Start-Sleep -Seconds 4

if ($process.HasExited) {
    Remove-Item $pidFile -ErrorAction SilentlyContinue
    throw "O servidor não iniciou. Consulte logs/server-error.log."
}

Write-Host "ROTA iniciado!"
Write-Host "Endereco: http://127.0.0.1:8000"

Start-Process "http://127.0.0.1:8000"
