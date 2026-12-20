$ErrorActionPreference = 'Stop'
Push-Location -LiteralPath $PSScriptRoot
try {
    $build = 'tmp/pdfs'
    $output = 'output/pdf/arithmetic-tensor-geometry.pdf'
    New-Item -ItemType Directory -Force -Path $build, 'output/pdf' | Out-Null
    for ($pass = 1; $pass -le 4; $pass++) {
        Write-Host "XeLaTeX pass $pass"
        & xelatex -interaction=nonstopmode -halt-on-error -file-line-error "-output-directory=$build" main.tex > "$build/compile.txt"
        if ($LASTEXITCODE -ne 0) {
            Get-Content -LiteralPath "$build/compile.txt" -Tail 25
            throw "XeLaTeX failed. See $build/main.log"
        }
        $issues = Select-String -Path "$build/main.log" -Pattern 'Rerun to get|Label\(s\) may have changed|undefined references|undefined citations'
        if ($pass -ge 2 -and -not $issues) { break }
    }
    if ($issues) { throw "Unresolved references. See $build/main.log" }
    Select-String -Path "$build/main.log" -Pattern 'Overfull|Missing character|LaTeX .*Warning:' |
        ForEach-Object { Write-Warning $_.Line }
    Copy-Item -LiteralPath "$build/main.pdf" -Destination $output -Force
    Get-Item -LiteralPath $output | Select-Object FullName, Length
}
finally {
    Pop-Location
}
