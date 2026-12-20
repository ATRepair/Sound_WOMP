"""Run every browser test against Sound-WOMP.html in headless Chromium.

From the repository root:

    pip install playwright numpy pillow
    python -m playwright install chromium
    python tests/make_fixtures.py
    python tests/run_all.py            # all tests
    python tests/run_all.py bluetooth  # only tests whose name contains "bluetooth"

Each test prints what it checked. A test fails if it exits with an error or
prints an "errors" list with JavaScript errors from the page (known
messages caused by the headless test browser are ignored).
Screenshots go to tests/out/.
"""
import ast, glob, os, re, subprocess, sys

# Messages caused by the test environment, not by the app:
# headless Chromium has no sound card, and some tests block a site on purpose.
IGNORE = re.compile(r"AudioContext encountered an error from the audio device|Failed to load resource: net::ERR_FAILED")


def real_errors(out):
    errs = []
    for m in re.finditer(r"^errors:?\s*(\[.*\])\s*$", out, re.M):
        try:
            errs += [e for e in ast.literal_eval(m.group(1)) if not IGNORE.search(str(e))]
        except Exception:
            errs.append(m.group(1))
    return errs


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
os.makedirs("tests/out", exist_ok=True)
if not os.path.exists("tests/fixtures/bell.wav"):
    subprocess.run([sys.executable, "tests/make_fixtures.py"], check=True)

pick = sys.argv[1] if len(sys.argv) > 1 else ""
tests = sorted(t for t in glob.glob("tests/test_*.py") if pick in os.path.basename(t))
failed = []
for t in tests:
    name = os.path.basename(t)
    r = subprocess.run([sys.executable, t], capture_output=True, text=True, timeout=300)
    out = r.stdout + r.stderr
    bad_errs = real_errors(out)
    ok = r.returncode == 0 and not bad_errs
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        failed.append(name)
        print("  " + out.strip().replace("\n", "\n  ")[-3000:])

print(f"\n{len(tests) - len(failed)}/{len(tests)} passed")
sys.exit(1 if failed else 0)
