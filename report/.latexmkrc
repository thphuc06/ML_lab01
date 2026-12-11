# latexmk: XeLaTeX + BibTeX, file build ra report/build/
$pdf_mode = 5;          # xelatex
$out_dir = 'build';
$bibtex_use = 2;        # chạy bibtex khi cần (report dùng \bibliography + unsrt)
# BibTeX chạy trong build/: đặt thư mục report lên đầu BIBINPUTS để luôn lấy đúng references.bib của repo,
# tránh trùng tên với references.bib của gói TeX khác trên máy.
use Cwd qw(getcwd);
my $report_dir = getcwd();
$report_dir =~ s{^/([a-zA-Z])/}{\U$1\E:/};   # perl của Git Bash trả /e/..., bibtex Windows cần E:/...
ensure_path('BIBINPUTS', $report_dir);
$xelatex = 'xelatex -interaction=nonstopmode -file-line-error -synctex=1 %O %S';
