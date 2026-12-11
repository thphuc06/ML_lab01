"""Đóng gói file nộp bài theo mục 4 của đề. Chủ: TV5.

Chạy ở thư mục gốc repo, sau khi đã build report (và có video demo):
    python scripts/make_submission.py
    python scripts/make_submission.py --allow-missing-video   # dùng khi test đóng gói trước khi nhận video

Tạo submission/Group <GROUP_ID>.zip gồm:
    data/            dữ liệu (raw + processed) ở gốc gói nộp theo yêu cầu đề
    source/          bản chạy độc lập: data/, src/, notebooks/, app/, scripts/, results/, pyproject.toml, requirements.txt
    requirements.txt cài được trực tiếp từ gốc gói nộp (trỏ -e ./source)
    README.md
    report.pdf       từ report/build/main.pdf
    demo.<ext>       video demo ứng dụng (nếu có)
    links.txt        link GitHub và thông tin dữ liệu
"""

import argparse
import re
import sys
import zipfile
from pathlib import Path

# Console Windows mặc định cp1252 không in được tiếng Việt: lỗi UnicodeEncodeError trước khi kịp ghi links.txt.
sys.stdout.reconfigure(encoding="utf-8")

GROUP_ID = "2"  # Mã nhóm chính thức dùng cho tên file nộp Group 2.zip
GITHUB_URL = "https://github.com/thphuc06/ML_lab01"
DATA_URL = ""  # Link Google Drive dự phòng (nếu dùng; hiện dữ liệu 86 KB đã có sẵn trong data/)
VIDEO_PATH = Path("submission/demo.mp4")  # Đặt video demo của TV3 ở đây trước khi nén nộp chính thức

ROOT = Path(__file__).resolve().parents[1]
SKIP_PARTS = {"node_modules", "dist", "__pycache__", ".ipynb_checkpoints", "build", ".venv", "submission", ".git"}
SKIP_NAMES = {".gitkeep", ".DS_Store"}
SOURCE_DIRS = ["data", "src", "notebooks", "app", "scripts", "results"]


def should_skip(path: Path) -> bool:
    if path.name in SKIP_NAMES or path.suffix == ".pyc":
        return True
    return any(part in SKIP_PARTS or part.endswith(".egg-info") for part in path.parts)


def add_tree(zf: zipfile.ZipFile, src: Path, arc_prefix: str) -> None:
    if not src.exists():
        return
    for path in sorted(src.rglob("*")):
        rel = path.relative_to(src)
        if path.is_file() and not should_skip(rel):
            zf.write(path, f"{arc_prefix}/{rel.as_posix()}")


def root_requirements_text(req_path: Path) -> str:
    """Chuyển dòng '-e .' thành '-e ./source' để cài trực tiếp từ thư mục gốc sau khi giải nén ZIP."""
    text = req_path.read_text(encoding="utf-8")
    return re.sub(r"(?m)^-e\s+\.\s*$", "-e ./source", text)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Đóng gói file nộp bài Lab 01.")
    parser.add_argument("--group-id", default=GROUP_ID, help="Mã nhóm dùng cho tên file ZIP.")
    parser.add_argument("--video", type=Path, default=VIDEO_PATH, help="Đường dẫn tới file video demo (tính từ gốc repo).")
    parser.add_argument("--out", type=Path, default=None, help="Đường dẫn file ZIP đầu ra (mặc định submission/Group <ID>.zip).")
    parser.add_argument(
        "--allow-missing-video",
        action="store_true",
        help="Cho phép đóng gói để kiểm thử khi chưa có video demo (TV3 bổ sung sau).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    report_pdf = ROOT / "report" / "build" / "main.pdf"
    video = args.video if args.video.is_absolute() else ROOT / args.video

    missing = []
    if not report_pdf.exists():
        missing.append(str(report_pdf.relative_to(ROOT)))
    if not video.exists() and not args.allow_missing_video:
        missing.append(str(video.relative_to(ROOT)) if video.is_relative_to(ROOT) else str(video))
    if missing:
        raise SystemExit(
            f"Thiếu file: {missing}. Build report (scripts/build_report.ps1) và đặt video trước "
            "(hoặc dùng --allow-missing-video khi kiểm thử)."
        )

    out = args.out if args.out is not None else ROOT / "submission" / f"Group {args.group_id}.zip"
    if not out.is_absolute():
        out = ROOT / out
    out.parent.mkdir(parents=True, exist_ok=True)

    req_file = ROOT / "requirements.txt"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        add_tree(zf, ROOT / "data", "data")
        for d in SOURCE_DIRS:
            add_tree(zf, ROOT / d, f"source/{d}")
        zf.write(ROOT / "pyproject.toml", "source/pyproject.toml")
        zf.write(req_file, "source/requirements.txt")
        zf.write(ROOT / "README.md", "README.md")
        zf.writestr("requirements.txt", root_requirements_text(req_file))
        zf.write(report_pdf, "report.pdf")
        if video.exists():
            zf.write(video, f"demo{video.suffix}")
        else:
            print("Lưu ý: chưa đính kèm video demo (--allow-missing-video).")
        zf.writestr(
            "links.txt",
            f"GitHub: {GITHUB_URL}\nData (dự phòng): {DATA_URL or 'có sẵn trong thư mục data/'}\n",
        )

    display_out = out.relative_to(ROOT) if out.is_relative_to(ROOT) else out
    print(f"Đã tạo {display_out}")


if __name__ == "__main__":
    main()
