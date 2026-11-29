$ErrorActionPreference = 'Stop'
Push-Location "$PSScriptRoot\..\..\backend"
try {
    python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
}
finally {
    Pop-Location
}
