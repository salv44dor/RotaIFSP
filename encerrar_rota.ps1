$root = $PSScriptRoot
$pidFile = Join-Path $root "logs\rota.pid"

if (!(Test-Path $pidFile)) {
    Write-Host "Nenhum servidor registrado."
    exit
}

$serverPid = [int](Get-Content $pidFile)

$process = Get-Process -Id $serverPid -ErrorAction SilentlyContinue

if ($process) {
    Stop-Process -Id $serverPid -Force
    Write-Host "Servidor ROTA encerrado."
}
else {
    Write-Host "Servidor já estava encerrado."
}

Remove-Item $pidFile -Force -ErrorAction SilentlyContinue
