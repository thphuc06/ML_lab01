# Build report bằng latexmk (hoặc tự động fallback sang xelatex + bibtex nếu máy thiếu perl).
# Chạy ở thư mục gốc repo:
#   .\scripts\build_report.ps1          build một lần
#   .\scripts\build_report.ps1 -Watch   tự build lại mỗi khi lưu file .tex (cần latexmk + perl)
#   .\scripts\build_report.ps1 -Clean   xoá file build
param(
    [switch]$Watch,
    [switch]$Clean
)

$ErrorActionPreference = "Stop"

# Gọi chương trình ngoài (latexmk, xelatex, bibtex, biber) và chỉ dựa vào mã thoát $LASTEXITCODE.
# Windows PowerShell 5.1 coi mọi dòng stderr của chương trình ngoài là lỗi khi ErrorActionPreference = "Stop"
# (latexmk luôn in "Reverting Windows console CPs..." ra stderr), nên tạm hạ xuống "Continue" trong lúc gọi.
function Invoke-Tool {
    param([string]$Exe, [string[]]$ToolArgs)
    $old = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    try { & $Exe @ToolArgs 2>&1 | ForEach-Object { "$_" } }
    finally { $ErrorActionPreference = $old }
}
Push-Location (Join-Path $PSScriptRoot "..\report")
try {
    $hasLatexmk = (Get-Command latexmk -ErrorAction SilentlyContinue) -and (Get-Command perl -ErrorAction SilentlyContinue)

    if ($Clean) {
        if ($hasLatexmk) {
            Invoke-Tool latexmk @("-C", "main.tex")
        }
        elseif (Test-Path "build") {
            Remove-Item -Recurse -Force "build"
        }
    }
    elseif ($Watch) {
        if (-not $hasLatexmk) { throw "Chế độ -Watch cần latexmk và perl." }
        Invoke-Tool latexmk @("-pvc", "main.tex")
    }
    elseif ($hasLatexmk) {
        Invoke-Tool latexmk @("main.tex")
        if ($LASTEXITCODE -ne 0) { throw "latexmk lỗi, xem report/build/main.log" }
        Write-Host "Xong: report/build/main.pdf"
    }
    else {
        New-Item -ItemType Directory -Force -Path "build" | Out-Null
        # .bbl cũ (từ lần build trước hoặc bản biblatex khác) có thể làm lượt 1 lỗi trước khi biber kịp
        # sinh lại, nên xoá đi; biber/bibtex bên dưới luôn tạo lại file này.
        Remove-Item -Force -ErrorAction SilentlyContinue "build/main.bbl"
        Invoke-Tool xelatex @("-interaction=nonstopmode", "-file-line-error", "-output-directory=build", "main.tex")
        if ($LASTEXITCODE -ne 0) { throw "xelatex (lượt 1) lỗi, xem report/build/main.log" }
        if (Test-Path "build/main.bcf") {
            Invoke-Tool biber @("--input-directory=build", "--output-directory=build", "main")
            if ($LASTEXITCODE -ne 0) { throw "biber lỗi, xem report/build/main.blg" }
        }
        else {
            $oldBibInputs = $env:BIBINPUTS
            $env:BIBINPUTS = "$((Get-Location).Path);$oldBibInputs"
            try {
                Push-Location "build"
                try {
                    Invoke-Tool bibtex @("main")
                    if ($LASTEXITCODE -ne 0) { throw "bibtex lỗi, xem report/build/main.blg" }
                }
                finally {
                    Pop-Location
                }
            }
            finally {
                $env:BIBINPUTS = $oldBibInputs
            }
        }
        Invoke-Tool xelatex @("-interaction=nonstopmode", "-file-line-error", "-output-directory=build", "main.tex")
        if ($LASTEXITCODE -ne 0) { throw "xelatex (lượt 2) lỗi, xem report/build/main.log" }
        Invoke-Tool xelatex @("-interaction=nonstopmode", "-file-line-error", "-output-directory=build", "main.tex")
        if ($LASTEXITCODE -ne 0) { throw "xelatex (lượt 3) lỗi, xem report/build/main.log" }
        Write-Host "Xong: report/build/main.pdf"
    }
}
finally {
    Pop-Location
}
