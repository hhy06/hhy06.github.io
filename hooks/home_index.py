"""Generate a "recent posts" list on the homepage.

Fill the `<!-- recent-posts -->` marker in `docs/index.md` with the most
recent dated documents (filename prefix YYYYMMDD), newest first.
"""

from __future__ import annotations

import re
from pathlib import Path

MARKER = "<!-- recent-posts -->"
RECENT_COUNT = 10
DATE_PREFIX = re.compile(r"^(\d{4})(\d{2})(\d{2})")
HEADING = re.compile(r"^#\s*(.+?)\s*$", re.M)


def _post_info(file):
    match = DATE_PREFIX.match(Path(file.src_path).name)
    if not match:
        return None
    date = f"{match.group(1)}-{match.group(2)}-{match.group(3)}"
    try:
        text = Path(file.abs_src_path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return date, file.name, file.src_path

    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            text = text[end + 4:]
    heading = HEADING.search(text)
    title = heading.group(1).strip() if heading else file.name
    return date, title, file.src_path


def on_page_markdown(markdown, *, page, config, files):
    if page.file.src_path != "index.md" or MARKER not in markdown:
        return markdown

    posts = []
    for file in files.documentation_pages():
        info = _post_info(file)
        if info is not None:
            posts.append(info)
    posts.sort(key=lambda item: (item[0], item[2]), reverse=True)

    lines = [f"- {date} · [{title}]({url})" for date, title, url in posts[:RECENT_COUNT]]
    return markdown.replace(MARKER, "\n".join(lines), 1)
