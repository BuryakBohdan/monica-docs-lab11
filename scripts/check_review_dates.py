import glob
import datetime
import re

today = datetime.date.today()
for path in sorted(glob.glob("docs/**/*.md", recursive=True)):
    text = open(path, encoding="utf-8").read()
    m = re.search(r"review_date:\s*(\d{4}-\d{2}-\d{2})", text)
    s = re.search(r"status:\s*(\w+)", text)
    if m:
        d = datetime.date.fromisoformat(m.group(1))
        state = "OVERDUE" if d < today else "OK"
        st = s.group(1) if s else "n/a"
        print(f"[{state}] {path} | status={st} | review_date={d}")
