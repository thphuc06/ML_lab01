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
Push-Location (Join-Path $PSScriptRoot "..\report")
try {
    $hasLatexmk = (Get-Command latexmk -ErrorAction SilentlyContinue) -and (Get-Command perl -ErrorAction SilentlyContinue)

    if ($Clean) {
        if ($hasLatexmk) {
            latexmk -C main.tex
        }
        elseif (Test-Path "build") {
            Remove-Item -Recurse -Force "build"
        }
    }
    elseif ($Watch) {
        if (-not $hasLatexmk) { throw "Chế độ -Watch cần latexmk và perl." }
        latexmk -pvc main.tex
    }
    elseif ($hasLatexmk) {
        latexmk main.tex
        if ($LASTEXITCODE -ne 0) { throw "latexmk lỗi, xem report/build/main.log" }
        Write-Host "Xong: report/build/main.pdf"
    }
    else {
        New-Item -ItemType Directory -Force -Path "build" | Out-Null
        # .bbl cũ (từ lần build trước hoặc bản biblatex khác) có thể làm lượt 1 lỗi trước khi biber kịp
        # sinh lại, nên xoá đi; biber/bibtex bên dưới luôn tạo lại file này.
        Remove-Item -Force -ErrorAction SilentlyContinue "build/main.bbl"
        xelatex -interaction=nonstopmode -file-line-error -output-directory=build main.tex
        if ($LASTEXITCODE -ne 0) { throw "xelatex (lượt 1) lỗi, xem report/build/main.log" }
        if (Test-Path "build/main.bcf") {
            biber --input-directory=build --output-directory=build main
            if ($LASTEXITCODE -ne 0) { throw "biber lỗi, xem report/build/main.blg" }
        }
        else {
            $oldBibInputs = $env:BIBINPUTS
            $env:BIBINPUTS = "$((Get-Location).Path);$oldBibInputs"
            try {
                Push-Location "build"
                try {
                    bibtex main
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
        xelatex -interaction=nonstopmode -file-line-error -output-directory=build main.tex
        if ($LASTEXITCODE -ne 0) { throw "xelatex (lượt 2) lỗi, xem report/build/main.log" }
        xelatex -interaction=nonstopmode -file-line-error -output-directory=build main.tex
        if ($LASTEXITCODE -ne 0) { throw "xelatex (lượt 3) lỗi, xem report/build/main.log" }
        Write-Host "Xong: report/build/main.pdf"
    }
}
finally {
    Pop-Location
}
