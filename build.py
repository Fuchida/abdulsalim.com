"""Build the site: renders posts/<year>/<slug>.md into writing/<slug>/index.html
and lists them, grouped by year, below the intro in index.html.

Usage: .venv/bin/python build.py
"""
import html
import shutil
from collections import defaultdict
from pathlib import Path
from string import Template

import markdown
from pygments.formatters import HtmlFormatter

ROOT = Path(__file__).parent
POSTS = ROOT / "posts"
OUT = ROOT / "writing"
TEMPLATES = ROOT / "templates"


def load_post(path):
    md = markdown.Markdown(extensions=["meta", "fenced_code", "codehilite"],
                           extension_configs={"codehilite": {"guess_lang": False}})
    body = md.convert(path.read_text())
    meta = {key: " ".join(values).strip() for key, values in md.Meta.items()}
    return {
        "slug": path.stem,
        "year": path.parent.name,
        "title": meta.get("title", path.stem),
        "date": meta.get("date", path.parent.name),
        "body": body,
    }


def main():
    posts = [load_post(p) for p in POSTS.glob("*/*.md")]
    post_template = Template((TEMPLATES / "post.html").read_text())
    index_template = Template((TEMPLATES / "index.html").read_text())

    shutil.rmtree(OUT, ignore_errors=True)
    for post in posts:
        page = OUT / post["slug"] / "index.html"
        page.parent.mkdir(parents=True)
        page.write_text(post_template.substitute(
            title=html.escape(post["title"]), date=post["date"], body=post["body"]))

    by_year = defaultdict(list)
    for post in posts:
        by_year[post["year"]].append(post)

    sections = []
    for year in sorted(by_year, reverse=True):
        items = sorted(by_year[year], key=lambda p: (p["date"], p["title"]), reverse=True)
        links = "\n".join(
            f'                <li><a href="/writing/{p["slug"]}/">{html.escape(p["title"])}</a></li>'
            for p in items)
        sections.append(f"            <h2>{year}</h2>\n            <ul>\n{links}\n            </ul>")

    (ROOT / "index.html").write_text(index_template.substitute(writing="\n".join(sections)))
    (ROOT / "assets/css/code.css").write_text(HtmlFormatter(style="friendly").get_style_defs(".codehilite"))
    print(f"Built {len(posts)} posts")


if __name__ == "__main__":
    main()
