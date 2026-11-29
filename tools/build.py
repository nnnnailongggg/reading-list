"""Render the static site from data/books.json using only the Python standard library."""

import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE_SIZE = 16


def shelf_card(book):
    # This label preserves legacy short category names and priority styling.
    metadata = book["shelfMetaHtml"]
    for suffix in (" · 在读", " · 待读", " · 已读"):
        metadata = metadata.removesuffix(suffix)
    status = book["directory"]["status"]
    if status == "在读":
        if 'class="rs-status"' not in metadata:
            metadata += ' · <span class="rs-status">在读</span>'
    else:
        metadata = metadata.replace(' · <span class="rs-status">在读</span>', '')
        if status != "—":
            metadata += " · " + escape(status)
    notes = "".join(f'<div class="rs-note">{escape(line)}</div>' for line in book["notes"])
    return (
        f'<article class="rs-card" data-cat="{book["category"]}" data-pr="{escape(book["priority"])}">'
        f'<div class="rs-mat"><img src="./{escape(book["cover"])}" alt="{escape(book["coverAlt"])}"></div>'
        f'<h3 class="rs-title">{escape(book["title"])}</h3>'
        f'<div class="rs-author">{escape(book["author"])}</div>'
        f'<div class="rs-meta">{metadata}<span class="rs-score"> · 推荐 {book["score"]} 分</span></div>'
        f'{notes}<details class="rs-review"><summary>内容与阅读价值</summary>'
        f'<p>{escape(book["introduction"])}</p>'
        f'<p><strong>阅读价值</strong>　{escape(book["readingValue"])}</p></details></article>'
    )


def directory_sections(categories, books):
    sections = []
    for category, label in enumerate(categories):
        items = [(position, book) for position, book in enumerate(books) if book["category"] == category]
        items.sort(key=lambda entry: entry[1]["directory"]["order"])
        priority_count = sum(book["directory"]["priority"].endswith("优先") for _, book in items)
        lines = []
        for position, book in items:
            entry = book["directory"]
            title = escape(book["title"])
            first_cell = f"<strong>{title}</strong>" if entry["emphasizedTitle"] else title
            values = [entry["author"], entry["priority"], entry["status"], str(book["score"]), str(position // PAGE_SIZE + 1)]
            lines.append(f"<tr><td>{first_cell}</td>" + "".join(f"<td>{escape(value)}</td>" for value in values) + "</tr>")
        columns = ("书名", "作者／编者", "顺序", "阅读状态", "推荐分", "书架页")
        table_header = "<tr>" + "".join(f"<th>{name}</th>" for name in columns) + "</tr>"
        sections.append(
            f"<details><summary>{escape(label)}　{len(items)} 本 · {priority_count} 本优先</summary>"
            f'<div class="tablewrap"><table>{table_header}{"".join(lines)}</table></div></details>'
        )
    return "\n".join(sections)


def main():
    source = json.loads((ROOT / "data/books.json").read_text(encoding="utf-8"))
    categories, books = source["categories"], source["books"]
    assert len({book["title"] for book in books}) == len(books), "书名必须可唯一识别"
    for book in books:
        if not 0 <= book["category"] < len(categories) or not (ROOT / book["cover"]).is_file():
            raise ValueError(f'分类或封面无效 {book["title"]}')
    total_priority = sum(book["directory"]["priority"].endswith("优先") for book in books)
    template = (ROOT / "tools/index.template.html").read_text(encoding="utf-8")
    replacements = {
        "__BOOK_COUNT__": str(len(books)),
        "__CATEGORY_COUNT__": str(len(categories)),
        "__PRIORITY_COUNT__": str(total_priority),
        "<!--CATEGORY_OPTIONS-->": "".join(f'<option value="{i}">{escape(name)}</option>' for i, name in enumerate(categories)),
        "<!--BOOK_CARDS-->": "\n".join(shelf_card(book) for book in books),
        "<!--DIRECTORY-->": directory_sections(categories, books),
    }
    for marker, value in replacements.items():
        if template.count(marker) != 1:
            raise ValueError(f"模板标记缺失或重复 {marker}")
        template = template.replace(marker, value, 1)
    (ROOT / "index.html").write_text(template, encoding="utf-8")


if __name__ == "__main__":
    main()
