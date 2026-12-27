"""Automatic checks for LSMA Introduction to Python, Independent project.

Run from the top folder of your copy:   python tests/check_results.py
It reads only the files you commit, uses the Python standard library only,
and prints PASS or FAIL for each item. It checks that the project is complete
enough to share; it does not mark the science. Use RUBRIC.md for that.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
FIGURES = ROOT / "figures"
DATA = ROOT / "data"
_failed = []

# Fingerprints of the untouched starter scripts
STARTERS = {
    "268b81781cfe09b3990d8f0026d7440fd577c05009035c4d5f7e67a7398936e1",  # scripts/analysis.py
    "544a02f2dea45959235bc1c0537481e7af3e272cfad10e7e6d48fca20505c7f8",  # scripts/get_data.py
}

PLAN_HEADINGS = ["Route", "Question", "Why it matters", "Data", "Methods", "Expected figures", "Risks"]
REPORT_HEADINGS = ["Summary", "Question", "Data", "Methods", "Results", "Discussion and limitations",
                   "Reproducibility", "AI use", "References"]
MIN_WORDS, MAX_WORDS = 1500, 2500
IMAGE_TYPES = {".png", ".svg", ".pdf", ".jpg", ".jpeg"}
MAX_FILE_MB = 50
PERSONAL_COLUMNS = {
    "name", "first_name", "last_name", "surname", "full_name", "patient_name",
    "email", "e_mail", "email_address", "address", "street_address", "home_address",
    "postcode", "post_code", "zip", "zipcode", "zip_code",
    "date_of_birth", "dob", "birth_date", "birthdate",
    "nhs", "nhs_number", "nhs_no", "phone", "phone_number", "telephone", "mobile",
}
SECRET_PATTERNS = [
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "a private key"),
    (r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_-]{20,}", "an API key (sk-...)"),
    (r"\bgh[pousr]_[A-Za-z0-9]{30,}", "a GitHub token"),
    (r"\bgithub_pat_[A-Za-z0-9_]{30,}", "a GitHub token"),
    (r"\bAKIA[0-9A-Z]{16}\b", "an AWS access key"),
    (r"\bAIza[0-9A-Za-z_-]{35}\b", "a Google API key"),
    (r"\bxox[abprs]-[A-Za-z0-9-]{10,}", "a Slack token"),
    (r"\bhf_[A-Za-z0-9]{30,}", "a Hugging Face token"),
    (r"(?i)\b(?:api[_-]?key|secret|token|password|passwd)\s*[:=]\s*['\"][^'\"\s]{12,}['\"]", "a hard-coded key or password"),
]
SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", "env", ".ipynb_checkpoints", "node_modules"}


class Fail(Exception):
    pass


def check(label):
    """Run one labelled check and print PASS or FAIL."""
    def wrap(fn):
        try:
            fn()
        except Fail as err:
            print(f"FAIL  {label}: {err}")
            _failed.append(label)
        except Exception as err:  # an unreadable file should guide, not crash
            print(f"FAIL  {label}: could not read your files ({type(err).__name__}: {err})")
            _failed.append(label)
        else:
            print(f"PASS  {label}")
        return fn
    return wrap


def finish():
    print()
    if _failed:
        print(f"{len(_failed)} check(s) failed. Read the messages above, fix that part and push again.")
        sys.exit(1)
    print("Every check passed. Your project is complete; review it against RUBRIC.md and share it.")


def need(path):
    path = Path(path)
    if not path.exists():
        raise Fail(f"{path.relative_to(ROOT)} not found; create it and commit it")
    return path


def read(path):
    return need(path).read_text(encoding="utf-8", errors="replace")


def strip_comments(text):
    return re.sub(r"<!--.*?-->", " ", text, flags=re.S)


def words(text):
    return re.findall(r"[A-Za-z0-9À-ɏ][\w'’.,%/-]*", text)


def sections(text):
    """Split Markdown into {heading: body} for level-2 headings."""
    found = {}
    parts = re.split(r"^##[ \t]+(.+?)[ \t]*#*[ \t]*$", text, flags=re.M)
    for i in range(1, len(parts), 2):
        found[parts[i].strip().lower()] = parts[i + 1]
    return found


def all_files():
    for path in ROOT.rglob("*"):
        if path.is_file() and not (set(path.relative_to(ROOT).parts[:-1]) & SKIP_DIRS):
            yield path


def fingerprint(path):
    text = path.read_text(encoding="utf-8", errors="replace").replace("\r", "")
    return hashlib.sha256(re.sub(r"\s+", " ", text).strip().encode()).hexdigest()


# ---------------------------------------------------------------- plan.md

@check("Plan · plan.md")
def _():
    text = strip_comments(read(ROOT / "plan.md"))
    found = sections(text)
    for h in PLAN_HEADINGS:
        if h.lower() not in found:
            raise Fail(f"plan.md has no heading '## {h}'; keep the headings from the template")
    route = re.search(r"Route\s*[:\-]?\s*\**\s*\(?([ABC])\b", found["route"])
    if not route:
        raise Fail("plan.md: under '## Route', write 'Route: A', 'Route: B' or 'Route: C'")
    for h in PLAN_HEADINGS[1:]:
        body = re.sub(r"^\s*[-*]?\s*\w+(?: \w+)?:\s*$", " ", found[h.lower()], flags=re.M)
        if len(words(body)) < 5:
            raise Fail(f"plan.md: the '{h}' section is still empty or the template text; fill it in "
                       "before you start the analysis")


# ---------------------------------------------------------------- report.md

def report():
    return sections(strip_comments(read(ROOT / "report.md")))


@check("Report · headings filled")
def _():
    found = report()
    for h in REPORT_HEADINGS:
        if h.lower() not in found:
            raise Fail(f"report.md has no heading '## {h}'; keep the headings exactly as in the template")
    for h in REPORT_HEADINGS:
        if h == "References":
            continue
        n = len(words(found[h.lower()]))
        if n < 25:
            raise Fail(f"report.md: the '{h}' section has {n} words; it is still empty or too short")


@check("Report · length")
def _():
    text = strip_comments(read(ROOT / "report.md"))
    text = re.split(r"^##[ \t]+References\b.*$", text, flags=re.M | re.I)[0]
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)  # image links are not words
    n = len(words(text))
    if not MIN_WORDS <= n <= MAX_WORDS:
        raise Fail(f"report.md has {n:,} words (not counting References); write between "
                   f"{MIN_WORDS:,} and {MAX_WORDS:,}")


@check("Report · AI use")
def _():
    body = report().get("ai use", "")
    if len(words(body)) < 25:
        raise Fail("report.md: say in '## AI use' which AI tools you used, what for and how you "
                   "checked the output; if you used none, say so in a sentence or two")


@check("Report · references")
def _():
    body = report().get("references", "")
    refs = [ln for ln in body.splitlines()
            if re.match(r"\s*(?:[-*+]|\d+[.)]|\[\d+\])\s+\S", ln) and len(words(ln)) >= 4]
    if len(refs) < 3:
        raise Fail(f"report.md: '## References' lists {len(refs)} reference(s); give at least 3 "
                   "(the dataset, the software, a paper or lesson), one per line starting with '- '")


# ---------------------------------------------------------------- figures

@check("Figures · figures/")
def _():
    if not FIGURES.is_dir():
        raise Fail("the figures/ folder is missing")
    images = sorted(p for p in FIGURES.rglob("*") if p.is_file() and p.suffix.lower() in IMAGE_TYPES)
    if len(images) < 3:
        raise Fail(f"figures/ has {len(images)} figure file(s) (png, svg, pdf or jpg); save at least 3")
    text = read(ROOT / "report.md")
    for p in images:
        rel = p.relative_to(ROOT).as_posix()
        size = p.stat().st_size
        if size <= 5000:
            raise Fail(f"{rel} is only {size} bytes; it looks empty. Save it at a higher dpi")
        if p.name not in text:
            raise Fail(f"{rel} is not referenced in report.md; show it with ![description]({rel}) "
                       "and discuss it, or remove it")


# ---------------------------------------------------------------- scripts

@check("Scripts · your code")
def _():
    if not SCRIPTS.is_dir():
        raise Fail("the scripts/ folder is missing")
    code = [p for p in SCRIPTS.rglob("*") if p.is_file() and p.suffix.lower() in {".py", ".ipynb"}
            and not (set(p.relative_to(ROOT).parts) & SKIP_DIRS)]
    if not code:
        raise Fail("scripts/ has no .py or .ipynb file; put your analysis code there")
    for p in code:
        if fingerprint(p) in STARTERS:
            continue
        if p.suffix.lower() == ".ipynb":
            if '"cell_type": "code"' in p.read_text(encoding="utf-8", errors="replace"):
                return
            continue
        lines = [ln for ln in p.read_text(encoding="utf-8", errors="replace").splitlines()
                 if ln.strip() and not ln.strip().startswith("#")]
        if len(lines) >= 10:
            return
    raise Fail("every script in scripts/ is still the untouched starter (or nearly empty); "
               "write your analysis in scripts/analysis.py or your own script or notebook")


@check("Scripts · run command")
def _():
    pattern = re.compile(r"(?:python3?|py|jupyter|ipython|uv run|make)\b[^\n]*?\bscripts/[\w./-]+\.(?:py|ipynb)\b")
    for name in ("report.md", "README.md"):
        path = ROOT / name
        if path.exists() and pattern.search(strip_comments(path.read_text(encoding="utf-8", errors="replace"))):
            return
    raise Fail("give the one-line command that reruns your analysis, for example in a code block "
               "under '## Reproducibility' in report.md (python followed by your script in scripts/)")


# ---------------------------------------------------------------- data

@check("Data · data/README.md")
def _():
    text = strip_comments(read(DATA / "README.md"))
    if not re.search(r"(?im)^\s*[-*]?\s*\**Link\**\s*:\s*\S*https?://\S+", text):
        raise Fail("data/README.md: give the link (https://...) of at least one source after 'Link:'")
    if not re.search(r"(?im)^\s*[-*]?\s*\**Licen[cs]e\**\s*:\s*\S{2,}", text):
        raise Fail("data/README.md: give the licence of each source after 'Licence:' "
                   "(for example CC BY 4.0, CC0, or 'synthetic, made by scripts/...')")
    if not re.search(r"(?i)no personal data", text):
        raise Fail("data/README.md: keep the statement that the project contains no personal data")


@check("Data · no large files")
def _():
    for p in all_files():
        mb = p.stat().st_size / 1_000_000
        if mb > MAX_FILE_MB:
            raise Fail(f"{p.relative_to(ROOT).as_posix()} is {mb:.0f} MB; files over {MAX_FILE_MB} MB must "
                       "not be committed. Remove it, fetch it with scripts/get_data.py into data/raw/ instead")


# ---------------------------------------------------------------- safety

@check("Safety · no secrets")
def _():
    me = Path(__file__).resolve()
    for p in all_files():
        rel = p.relative_to(ROOT).as_posix()
        if p.name == ".env" or p.suffix.lower() in {".pem", ".key", ".token"} or p.name in {"id_rsa", "id_ed25519"}:
            raise Fail(f"{rel} looks like a secrets file; delete it from the repository and change the key")
        if p.resolve() == me or p.stat().st_size > 5_000_000:
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for pat, what in SECRET_PATTERNS:
            if re.search(pat, text):
                raise Fail(f"{rel} seems to contain {what}. Remove it, read keys from an environment "
                           "variable instead, and cancel the key with its provider")


@check("Safety · no personal data")
def _():
    for p in all_files():
        if p.suffix.lower() not in {".csv", ".tsv"}:
            continue
        try:
            with p.open(encoding="utf-8-sig", errors="replace") as fh:
                header = fh.readline()
        except OSError:
            continue
        sep = "\t" if "\t" in header else (";" if header.count(";") > header.count(",") else ",")
        for col in header.split(sep):
            key = re.sub(r"[\s\-.]+", "_", col.strip().strip('"\'').lower()).strip("_")
            if key in PERSONAL_COLUMNS:
                raise Fail(f"{p.relative_to(ROOT).as_posix()} has a column '{col.strip()}', which looks like "
                           "personal data. Remove it; if it is not about a person (for example a gene "
                           "name), rename it, such as gene_name")


# ---------------------------------------------------------------- checklist

@check("Checklist · CHECKLIST.md")
def _():
    lines = [ln.rstrip() for ln in read(ROOT / "CHECKLIST.md").splitlines() if ln.strip()]
    boxes = [ln for ln in lines if re.match(r"\s*[-*]\s+\[[ xX]\]", ln)]
    if not boxes:
        raise Fail("CHECKLIST.md has no boxes; restore it from the template")
    open_boxes = [ln for ln in boxes if re.match(r"\s*[-*]\s+\[ \]", ln)]
    if open_boxes:
        item = re.sub(r"\s*[-*]\s+\[ \]\s*", "", open_boxes[0])
        raise Fail(f"{len(open_boxes)} box(es) not ticked yet, starting with: '{item}'")
    if not re.match(r"\s*[-*]\s+\[[xX]\]\s+Ready to share\s*$", lines[-1]):
        raise Fail("the last line of CHECKLIST.md must be '- [x] Ready to share'")


finish()
