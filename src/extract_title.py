import re


def extract_title(markdown: str) -> str:
    for raw_line in markdown.split("\n"):
        line = raw_line.strip()
        if not line.startswith("#"):
            continue
        if line.startswith("##"):
            continue
        m = re.match(r"^# (.+)$", line)
        if m:
            return m.group(1).strip()
    raise ValueError("Document must contain an h1 heading (a single line starting with '# ')")
