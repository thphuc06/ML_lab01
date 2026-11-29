# latexmk: XeLaTeX + biber, file build ra report/build/
$pdf_mode = 5;          # xelatex
$out_dir = 'build';
$bibtex_use = 2;        # chạy biber khi cần
$xelatex = 'xelatex -interaction=nonstopmode -file-line-error -synctex=1 %O %S';
