"""Fail when an internal link, anchor or image is broken in Markdown or HTML.

Usage: python tools/check_links.py [root]   (exit 1 and a list when something is broken)

Checks relative links, `#anchors` (Markdown headings and HTML ids) and images.
External URLs (http, https, mailto, ...) are not fetched. Standard library only.
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

SKIP_DIRS = {".git", "node_modules", "_site", ".venv", "venv", "__pycache__"}
FENCE = re.compile(r"^\s*(```|~~~).*?^\s*\1[^\n]*$", re.S | re.M)
CODE_SPAN = re.compile(r"`[^`\n]*`")
MD_LINK = re.compile(r"!?\[(?:[^\[\]]|\[[^\]]*\])*\]\(\s*<?([^)\s>]+)>?(?:\s+[\"'][^)]*[\"'])?\s*\)")
MD_REF = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*<?(\S+?)>?(?:\s+.*)?$", re.M)
HTML_ATTR = re.compile(r"<(?:a|img|link|source|script)\b[^>]*?\b(?:href|src)\s*=\s*[\"']([^\"']+)[\"']", re.I)
HEADING = re.compile(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$", re.M)
HTML_ID = re.compile(r"\b(?:id|name)\s*=\s*[\"']([^\"']+)[\"']", re.I)


def slug(heading):
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    text = re.sub(r"[`*~]|<[^>]+>", "", text)
    text = re.sub(r"[^\w\- ]", "", text.strip().lower())
    return text.replace(" ", "-")


def anchors(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    found = set(HTML_ID.findall(text))
    if path.suffix.lower() == ".md":
        seen = {}
        for h in HEADING.findall(FENCE.sub("", text)):
            s = slug(h)
            n = seen.get(s, 0)
            seen[s] = n + 1
            found.add(s if n == 0 else f"{s}-{n}")
    return found


def targets(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    if path.suffix.lower() == ".md":
        text = CODE_SPAN.sub("", FENCE.sub("", text))
        return MD_LINK.findall(text) + MD_REF.findall(text) + HTML_ATTR.findall(text)
    return HTML_ATTR.findall(text)


def files(root):
    for p in sorted(root.rglob("*")):
        if p.is_file() and p.suffix.lower() in {".md", ".html"} \
                and not SKIP_DIRS & set(p.relative_to(root).parts):
            yield p


def check(root):
    root = Path(root).resolve()
    problems, cache = [], {}
    for src in files(root):
        rel = src.relative_to(root).as_posix()
        for raw in targets(src):
            parts = urlsplit(raw)
            if parts.scheme or parts.netloc or raw.startswith("//"):
                continue
            path, frag = unquote(parts.path), unquote(parts.fragment)
            if not path:
                dest = src
            else:
                base = root if path.startswith("/") else src.parent
                dest = (base / path.lstrip("/")).resolve()
                if not dest.exists():
                    problems.append(f"{rel}: missing target {raw}")
                    continue
                if dest.is_dir():
                    index = [dest / n for n in ("index.html", "README.md") if (dest / n).is_file()]
                    dest = index[0] if index else dest
            if frag and frag.lower() != "top" and dest.is_file() and dest.suffix.lower() in {".md", ".html"}:
                if dest not in cache:
                    cache[dest] = anchors(dest)
                if frag not in cache[dest] and frag.lower() not in {a.lower() for a in cache[dest]}:
                    problems.append(f"{rel}: missing anchor {raw}")
    return problems


def main(argv):
    root = Path(argv[1]) if len(argv) > 1 else Path.cwd()
    problems = check(root)
    for p in problems:
        print(p)
    print(f"{len(problems)} broken link(s)" if problems else "links ok")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
