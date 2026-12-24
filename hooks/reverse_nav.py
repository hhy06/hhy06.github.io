"""Show newest root-level pages first in the MkDocs sidebar.

Pages are named with a YYYYMMDD prefix, so MkDocs' default alphabetical
order is chronological ascending. Reverse root-level pages by filename
while keeping index.md first and directory sections last.
"""


def on_nav(nav, config, files):
    def is_page(item):
        return getattr(item, "file", None) is not None

    home = [i for i in nav.items if is_page(i) and i.file.src_path == "index.md"]
    sections = [i for i in nav.items if not is_page(i)]
    root_pages = [
        i for i in nav.items
        if is_page(i) and i.file.src_path != "index.md" and "/" not in i.file.src_path
    ]
    other = [
        i for i in nav.items
        if is_page(i) and i.file.src_path != "index.md" and "/" in i.file.src_path
    ]
    nav.items[:] = (
        home + sorted(root_pages, key=lambda i: i.file.src_path, reverse=True) + other + sections
    )
