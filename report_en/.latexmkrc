# latexmk: XeLaTeX + BibTeX, output goes to report_en/build/
$pdf_mode = 5;          # xelatex
$out_dir = 'build';
$bibtex_use = 2;        # run bibtex when needed (the report uses \bibliography + unsrt)
# BibTeX runs inside build/: put the report_en folder first on BIBINPUTS so it always picks this repo's references.bib,
# not a same-named references.bib from another TeX package on the machine.
use Cwd qw(getcwd);
my $report_dir = getcwd();
$report_dir =~ s{^/([a-zA-Z])/}{\U$1\E:/};   # Git Bash perl returns /e/..., Windows bibtex needs E:/...
ensure_path('BIBINPUTS', $report_dir);
$xelatex = 'xelatex -interaction=nonstopmode -file-line-error -synctex=1 %O %S';
