import os
import sys
import argparse
from pdfminer.high_level import extract_text

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "app", "data")
STATIC_CV_DIR = os.path.join(ROOT, "app", "static", "cv")


def default_pdf_name(lang: str) -> str:
    return f"CV-JinhaoZhao-Dec2025-{lang}.pdf"


def locate_pdf(lang: str, explicit: str | None) -> str | None:
    # Priority: explicit path > static/cv > repo root
    if explicit:
        path = os.path.abspath(os.path.join(ROOT, explicit)) if not os.path.isabs(explicit) else explicit
        return path if os.path.exists(path) else None

    name = default_pdf_name(lang)
    static_path = os.path.join(STATIC_CV_DIR, name)
    if os.path.exists(static_path):
        return static_path

    root_path = os.path.join(ROOT, name)
    if os.path.exists(root_path):
        return root_path

    return None


def main():
    parser = argparse.ArgumentParser(description="Extract CV text from PDF into Markdown.")
    parser.add_argument("--lang", choices=["zh", "en"], default="zh", help="Language of the CV (affects defaults and heading)")
    parser.add_argument("--input", dest="input_path", default=None, help="Path to the input PDF (optional)")
    parser.add_argument("--no-copy", dest="no_copy", action="store_true", help="Do not copy PDF into app/static/cv/")
    args = parser.parse_args()

    pdf_src = locate_pdf(args.lang, args.input_path)
    if not pdf_src:
        default_name = default_pdf_name(args.lang)
        print(f"PDF not found. Provide --input or place '{default_name}' in repo root or app/static/cv/")
        sys.exit(1)

    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(STATIC_CV_DIR, exist_ok=True)

    # Extract text using pdfminer.six
    content = extract_text(pdf_src) or ""
    content = content.strip()
    content = "\n".join(line.rstrip() for line in content.splitlines())

    out_file = os.path.join(OUT_DIR, f"cv_{args.lang}.md")
    heading = "# 简历（中文提取）\n\n" if args.lang == "zh" else "# Curriculum Vitae (extracted)\n\n"
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(heading)
        f.write(content)

    if not args.no_copy:
        try:
            import shutil
            dst_pdf = os.path.join(STATIC_CV_DIR, os.path.basename(pdf_src) if args.input_path else default_pdf_name(args.lang))
            if os.path.abspath(pdf_src) != os.path.abspath(dst_pdf):
                shutil.copy2(pdf_src, dst_pdf)
            print(f"Copied PDF to: {dst_pdf}")
        except Exception as e:
            print(f"Warning: could not copy PDF to static dir: {e}")

    print(f"Extracted text written to: {out_file}")


if __name__ == "__main__":
    main()
