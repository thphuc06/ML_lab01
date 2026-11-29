"""Đóng gói file nộp bài theo mục 4 của đề. Chủ: TV5.

Chạy ở thư mục gốc repo, sau khi đã build report và có video:
    python scripts/make_submission.py

Tạo submission/Group <GROUP_ID>.zip gồm:
    data/            dữ liệu (raw + processed)
    source/          src/, notebooks/, app/ (bỏ node_modules, dist), scripts/, results/
    requirements.txt
    report.pdf       từ report/build/main.pdf
    demo video       VIDEO_PATH
    links.txt        link GitHub và link dữ liệu dự phòng
"""

import zipfile
from pathlib import Path

GROUP_ID = "[Group-ID]"  # TODO(TV5): điền Group ID thật
GITHUB_URL = "https://github.com/thphuc06/ML_lab01"
DATA_URL = ""  # TODO(TV1): link Google Drive dự phòng (nếu có)
VIDEO_PATH = Path("submission/demo.mp4")  # TODO(TV3): đặt video demo ở đây

ROOT = Path(__file__).resolve().parents[1]
SKIP_PARTS = {"node_modules", "dist", "__pycache__", ".ipynb_checkpoints", "build", ".venv"}
SOURCE_DIRS = ["src", "notebooks", "app", "scripts", "results"]


def add_tree(zf: zipfile.ZipFile, src: Path, arc_prefix: str) -> None:
    for path in sorted(src.rglob("*")):
        if path.is_file() and not SKIP_PARTS.intersection(path.parts) and path.name != ".gitkeep":
            zf.write(path, f"{arc_prefix}/{path.relative_to(src).as_posix()}")


def main() -> None:
    report_pdf = ROOT / "report" / "build" / "main.pdf"
    video = ROOT / VIDEO_PATH
    missing = [str(p.relative_to(ROOT)) for p in (report_pdf, video) if not p.exists()]
    if missing:
        raise SystemExit(f"Thiếu file: {missing}. Build report (scripts/build_report.ps1) và đặt video trước.")

    out = ROOT / "submission" / f"Group {GROUP_ID}.zip"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        add_tree(zf, ROOT / "data", "data")
        for d in SOURCE_DIRS:
            add_tree(zf, ROOT / d, f"source/{d}")
        zf.write(ROOT / "pyproject.toml", "source/pyproject.toml")
        zf.write(ROOT / "README.md", "README.md")
        zf.write(ROOT / "requirements.txt", "requirements.txt")
        zf.write(report_pdf, "report.pdf")
        zf.write(video, f"demo{video.suffix}")
        zf.writestr("links.txt", f"GitHub: {GITHUB_URL}\nData (dự phòng): {DATA_URL or 'có sẵn trong thư mục data/'}\n")
    print(f"Đã tạo {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
