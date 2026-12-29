#!/usr/bin/env python3
"""Convert docs/wiki/github/*.md to MediaWiki markup in docs/wiki/mediawiki/.

    python3 tools/md2wiki.py [--check]     --check fails if any output is out of date

The Markdown pages are the single source. HTML comments of the form
<!-- infobox key=value; key=value --> and <!-- category Name --> become a
MediaWiki infobox table and category links. The level 1
heading is the page title: a technical page is a subpage, "Kaboing/Technical".
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "docs" / "wiki"


def title(stem):
    """The level 1 heading of a page is its title."""
    p = ROOT / "github" / (stem + ".md")
    m = p.exists() and re.search(r"^# (.+)", p.read_text(encoding="utf-8"), re.M)
    if not m:
        sys.exit(f"link to a page that does not exist: {stem}.md")
    return m[1].strip()


def inline(s):
    keep = []

    def stash(m):
        body = m[1].replace("&#124;", "|").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        body = body.replace("|", "&#124;")
        if re.search(r"[\[\]{}'*#~|]", body):
            body = f"<nowiki>{body}</nowiki>"
        keep.append(f"<code>{body}</code>")
        return f"\0{len(keep) - 1}\0"
    s = re.sub(r"`([^`]+)`", stash, s)

    def link(m):
        text, url = m[1], m[2]
        if re.match(r"https?:", url):
            return f"[{url} {text}]"
        page, _, frag = url.partition("#")
        page = title(page.removesuffix(".md")) if page else ""
        if frag:
            page += "#" + frag.replace("-", " ").capitalize()
        return f"[[{page}]]" if page == text else f"[[{page}|{text}]]"
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, s)
    s = re.sub(r"\*\*(.+?)\*\*", r"'''\1'''", s)
    s = re.sub(r"(?<![\w*])\*([^*\s][^*]*?)\*(?![\w*])", r"''\1''", s)
    return re.sub(r"\0(\d+)\0", lambda m: keep[int(m[1])], s)


def cells(row):
    row = row.strip().strip("|")
    return [c.strip().replace("\\|", "&#124;") for c in re.split(r"(?<!\\)\|", row)]


def unwrap(lines):
    """Join wrapped lines, because MediaWiki ends a list item at the line break."""
    out, code, block = [], False, r"\s*([-*>] |\d+\. )|#|\||<!--|```|\s*$"
    for ln in lines:
        plain = not code and not re.match(block, ln)
        if plain and out and re.match(r"\s*([-*>] |\d+\. )|(?!#|\||<!--|```)\s*\S", out[-1]):
            out[-1] += " " + ln.strip()
        else:
            out.append(ln)
        if ln.startswith("```"):
            code = not code
    return out


def convert(text):
    out, cats, src, i = [], [], unwrap(text.split("\n")), 0
    while i < len(src):
        ln = src[i]
        if m := re.match(r"<!-- infobox (.+?) -->", ln):
            out.append('{| class="wikitable infobox" style="float:right; margin-left:1em"')
            for kv in m[1].split(";"):
                k, _, v = kv.partition("=")
                out += ["|-", f"! {k.strip()}", f"| {inline(v.strip())}"]
            out.append("|}")
        elif m := re.match(r"<!-- category (.+?) -->", ln):
            cats.append(f"[[Category:{m[1]}]]")
        elif ln.startswith("```"):
            lang = ln[3:].strip()
            body = []
            i += 1
            while not src[i].startswith("```"):
                body.append(src[i])
                i += 1
            tag = f'syntaxhighlight lang="{ {"asm": "asm", "sh": "bash"}.get(lang, lang) or "text"}"'
            out += [f"<{tag}>"] + body + ["</syntaxhighlight>"]
        elif m := re.match(r"(#+) (.+)", ln):
            n = len(m[1])
            if n > 1:  # the level 1 heading is the page title
                out.append("=" * n + " " + inline(m[2]) + " " + "=" * n)
        elif ln.startswith("|") and i + 1 < len(src) and re.match(r"\|[\s:|-]+\|?$", src[i + 1]):
            align = ["right" if c.endswith(":") and not c.startswith(":") else "" for c in cells(src[i + 1])]
            out += ['{| class="wikitable sortable"', "! " + " !! ".join(inline(c) for c in cells(ln))]
            i += 2
            while i < len(src) and src[i].startswith("|"):
                out.append("|-")
                for c, al in zip(cells(src[i]), align):
                    out.append(('| style="text-align:right" | ' if al else "| ") + inline(c))
                i += 1
            out.append("|}")
            continue
        elif m := re.match(r"( *)[-*] (.+)", ln):
            out.append("*" * (len(m[1]) // 2 + 1) + " " + inline(m[2]))
        elif m := re.match(r"( *)\d+\. (.+)", ln):
            out.append("#" * (len(m[1]) // 3 + 1) + " " + inline(m[2]))
        elif m := re.match(r"> ?(.*)", ln):
            out.append(": " + inline(m[1]))
        elif not ln.startswith("<!--"):
            out.append(inline(ln))
        i += 1
    body = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()
    return body + "\n" + ("\n" + "\n".join(cats) + "\n" if cats else "")


def main():
    stale, dest = [], ROOT / "mediawiki"
    dest.mkdir(parents=True, exist_ok=True)
    want = set()
    for p in sorted((ROOT / "github").glob("*.md")):
        if p.name.startswith("_"):
            continue
        q = dest / (p.stem + ".wiki")  # upload under the title in the first line
        want.add(q)
        new = f"<!-- Page title: {title(p.stem)} -->\n" + convert(p.read_text(encoding="utf-8"))
        if not q.exists() or q.read_text(encoding="utf-8") != new:
            stale.append(q.name)
            if "--check" not in sys.argv:
                q.write_text(new, encoding="utf-8")
    stale += [q.name for q in dest.glob("*.wiki") if q not in want]
    print("changed:", ", ".join(stale) if stale else "nothing")
    if "--check" in sys.argv and stale:
        sys.exit(1)


if __name__ == "__main__":
    main()
