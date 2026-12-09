$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
& python (Join-Path $root "memory_cli.py") validate
exit $LASTEXITCODE
