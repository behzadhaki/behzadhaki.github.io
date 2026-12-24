#!/usr/bin/env python3
"""
check_resume.py
===============
Check that the resume PDFs can be read reliably by automated resume parsers.

Usage:
    python assets/cv_latex/check_resume.py                # the four built resumes
    python assets/cv_latex/check_resume.py some.pdf ...   # specific files

Exit code is 0 if nothing failed, 1 otherwise. Warnings do not fail the run.

Requirements: poppler (brew install poppler) and pypdf (pip install pypdf).

Each PDF is read with two independent extractors, because real parsers differ.
A word that only one of them reads correctly ("T echnology") counts as a failure.
Passing does not guarantee that every application system reads the file well.
"""

import re
import shutil
import subprocess
import sys
import unicodedata
from collections import Counter
from pathlib import Path

PDF_DIR = Path(__file__).resolve().parent.parent / "pdf"
DEFAULT = ["Resume_Behzad.pdf", "Resume_Behzad_WithSummary.pdf",
           "Resume_Behzad_Audio.pdf", "Resume_Behzad_Audio_WithSummary.pdf"]
MAX_PAGES = 2
MAX_MB = 2
SECTIONS = ["Skills", "Experience", "Education"]          # must appear, in this order
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
PHONE = re.compile(r"\+\d[\d ]{8,}\d")
DATES = re.compile(r"(?:19|20)\d\d\s*[–-]\s*(?:[A-Z][a-z]{2} )?(?:(?:19|20)\d\d|Present)")


def tool(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout


def words(text):
    return Counter(re.findall(r"[^\W_]+", text))


def check(pdf):
    """Return (failures, warnings) for one PDF."""
    from pypdf import PdfReader

    fails, warns = [], []
    reader = PdfReader(pdf)
    if reader.is_encrypted:
        return ["PDF is encrypted or restricted"], warns

    if len(reader.pages) > MAX_PAGES:
        fails.append(f"{len(reader.pages)} pages (limit {MAX_PAGES})")
    if pdf.stat().st_size > MAX_MB * 1e6:
        warns.append(f"file is larger than {MAX_MB} MB")
    if len(tool("pdfimages", "-list", str(pdf)).splitlines()) > 2:
        warns.append("contains images; parsers ignore any text inside them")

    # emb / sub / uni are the three yes/no columns before the object ID
    for line in tool("pdffonts", str(pdf)).splitlines()[2:]:
        flags = re.search(r"\b(yes|no)\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$", line)
        if flags and flags[1] == "no":
            fails.append(f"font not embedded: {line.split()[0]}")
        if flags and flags[3] == "no":
            fails.append(f"font has no Unicode map: {line.split()[0]}")

    texts = {
        "pdftotext": tool("pdftotext", "-enc", "UTF-8", str(pdf), "-"),
        "pypdf": "\n".join(p.extract_text() or "" for p in reader.pages),
    }
    for name, text in texts.items():
        if len(text.split()) < 200:
            fails.append(f"{name}: almost no text found (scanned or outlined PDF?)")
            continue
        bad = sorted({c for c in text if c == "\ufffd" or "\ufb00" <= c <= "\ufb06"
                      or unicodedata.category(c) == "Co"
                      or (unicodedata.category(c) == "Cc" and c not in "\n\r\t\f")})
        if bad:
            fails.append(f"{name}: unreadable or ligature characters {[hex(ord(c)) for c in bad]}")
        for label, pattern in (("email", EMAIL), ("phone number", PHONE), ("date ranges", DATES)):
            if not pattern.search(text):
                fails.append(f"{name}: no {label} found")
        lines = [l.strip() for l in text.splitlines()]
        missing = [s for s in SECTIONS if s not in lines]
        if missing:
            fails.append(f"{name}: section headings not on their own line: {', '.join(missing)}")
        elif sorted(SECTIONS, key=lines.index) != SECTIONS:
            fails.append(f"{name}: sections are read out of order")

    if any("almost no text" in f for f in fails):
        return fails, warns

    # Words hyphenated across a line break: some parsers glue them ("pipe-/organ" -> "pipeorgan")
    halves = Counter()
    for a, b in re.findall(r"([^\W_]+)-[ \t]*\n\s*([^\W_]+)", texts["pypdf"]):
        warns.append(f'"{a}-{b}" breaks across lines; some parsers read "{a}{b}"')
        halves.update([a, b, a + b])

    # Words the two parsers disagree on, i.e. split or glued by one of them
    a, b = words(texts["pdftotext"]), words(texts["pypdf"])
    for name, extra in (("pypdf", b - a), ("pdftotext", a - b)):
        broken = [w for w in (extra - halves) if len(w) > 3]
        if broken:
            other = "pdftotext" if name == "pypdf" else "pypdf"
            fails.append(f"words read by {name} but not by {other}: {', '.join(broken)}")
    return fails, warns


def main():
    missing = [t for t in ("pdftotext", "pdffonts", "pdfimages") if not shutil.which(t)]
    try:
        import pypdf  # noqa: F401
    except ImportError:
        missing.append("pypdf")
    if missing:
        sys.exit(f"Missing: {', '.join(missing)}. Run: brew install poppler; pip install pypdf")

    failed = False
    for pdf in [Path(p) for p in sys.argv[1:]] or [PDF_DIR / n for n in DEFAULT]:
        if not pdf.is_file():
            fails, warns = ["file not found"], []
        else:
            try:
                fails, warns = check(pdf)
            except Exception as e:
                fails, warns = [f"could not be read: {e}"], []
        failed |= bool(fails)
        print(f"{'FAIL' if fails else 'PASS'}  {pdf.name}")
        for f in fails:
            print(f"   ✗  {f}")
        for w in warns:
            print(f"   !  {w}")
    sys.exit(failed)


if __name__ == "__main__":
    main()
