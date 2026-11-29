$ErrorActionPreference = 'Stop'
Push-Location "$PSScriptRoot\..\..\frontend"
try {
    npm test
}
finally {
    Pop-Location
}
