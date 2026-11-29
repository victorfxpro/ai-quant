$ErrorActionPreference = 'Stop'
Push-Location "$PSScriptRoot\..\..\backend"
try {
    python -m pytest tests/smoke/test_health.py
}
finally {
    Pop-Location
}
