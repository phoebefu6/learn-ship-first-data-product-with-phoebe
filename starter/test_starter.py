"""python test_starter.py   Runs the product on a normal morning and on four bad ones."""
import subprocess
import sys
from pathlib import Path

from streamlit.testing.v1 import AppTest

H = Path(__file__).parent


def refresh(*args):
    r = subprocess.run([sys.executable, "refresh.py", *args], cwd=H, capture_output=True, text=True)
    return r.returncode, r.stdout.strip()


def page():
    at = AppTest.from_file(str(H / "app.py"), default_timeout=30).run()
    assert not at.exception, at.exception
    return at.title[0].value, [(m.label, m.value) for m in at.metric], [w.value for w in at.warning]


code, said = refresh("--today", "2021-05-08"); good = page()
print(said, good); assert code == 0 and not good[2]
for fault in ("late", "twice", "half", "zeros"):
    code, said = refresh("--today", "2021-05-09", "--fault", fault); now = page()
    print(fault, "|", said, "|", now[2]); assert code == 1 and now[:2] == good[:2] and len(now[2]) == 1
code, said = refresh("--today", "2021-05-09"); print(said, page()); assert code == 0 and not page()[2]
print("all passed")
