#!/usr/bin/env python3
"""Fetch a web page or PDF and print its readable text. Pure stdlib.

The capture step uses this tool so that a capture comes from the full page
text. A summarizing fetch tool can drop or round facts.

Usage:
    python3 -I tools/fetch_text.py <url> [--save DIR] [--max-chars N]
    python3 -I tools/fetch_text.py --file page.html

What it does:
- HTML: drops <script>, <style>, <nav>, <footer>, <svg>, and <noscript>.
  It marks headings with "#" and list items with "-", and keeps the
  target of an absolute link (http or https) when the link text differs from
  the URL. It drops relative targets.
- PDF: saves the file and prints its text with tools/pdftext.swift, which
  uses Apple's PDFKit (macOS only).
- It prints the HTTP status, the final URL after redirects, and the content
  type on the first lines, so the capture header can record them.

Exit codes: 0 = text printed; 1 = HTTP error or no text; 2 = usage error.
It never runs anything it downloads.
"""
from __future__ import annotations

import argparse
import codecs
import hashlib
import html
import re
import subprocess
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131 Safari/537.36")
SKIP = {"script", "style", "nav", "footer", "svg", "noscript", "template"}
BLOCK = {"p", "div", "section", "article", "main", "br", "tr", "table",
         "blockquote", "pre", "figure", "figcaption", "header", "dd", "dt"}
HEAD = {"h1": "#", "h2": "##", "h3": "###", "h4": "####", "h5": "#####", "h6": "######"}
PDF_MARKER_RE = re.compile(r"^(\[pages .*\]|=+ page \d+ =+)$", re.M)
PDFTEXT = Path(__file__).resolve().parent / "pdftext.swift"


class TextParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []
        self.skip = 0
        self.href: str | None = None
        self.link_text: list[str] = []
        self.title = ""
        self.in_title = False

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
            return
        if self.skip:
            return
        if tag == "title":
            self.in_title = True
        if tag in HEAD:
            self.out.append("\n\n" + HEAD[tag] + " ")
        elif tag == "li":
            self.out.append("\n- ")
        elif tag in BLOCK:
            self.out.append("\n")
        elif tag == "a":
            self.href = dict(attrs).get("href")
            self.link_text = []
        elif tag == "code":
            self.out.append("`")

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
            return
        if self.skip:
            return
        if tag == "title":
            self.in_title = False
        if tag in HEAD or tag in BLOCK:
            self.out.append("\n")
        elif tag == "a" and self.href:
            text = "".join(self.link_text).strip()
            if self.href.startswith("http") and text and text != self.href:
                self.out.append(f" <{self.href}>")
            self.href = None
        elif tag == "code":
            self.out.append("`")

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.skip:
            return
        self.out.append(data)
        if self.href is not None:
            self.link_text.append(data)

    def text(self) -> str:
        t = "".join(self.out)
        t = re.sub(r"[ \t\r\f\v]+", " ", t)
        t = re.sub(r" *\n *", "\n", t)
        t = re.sub(r"\n{3,}", "\n\n", t)
        return t.strip()


def decode(raw: bytes, ctype: str = "") -> str:
    """Decode HTML with its declared charset, else UTF-8. Warn on bad bytes."""
    m = (re.search(r"charset=[\"']?([\w.:-]+)", ctype, re.I)
         or re.search(r"<meta[^>]+charset=[\"']?([\w.:-]+)",
                      raw[:4096].decode("latin-1"), re.I))
    charset = m.group(1) if m else "utf-8"
    try:
        codecs.lookup(charset)
    except LookupError:
        print(f"warning: unknown charset {charset!r}; used utf-8", file=sys.stderr)
        charset = "utf-8"
    text = raw.decode(charset, "replace")
    bad = text.count("\ufffd")
    if bad:
        print(f"warning: {bad} character(s) did not decode as {charset}",
              file=sys.stderr)
    return text


def html_to_text(raw: bytes, ctype: str = "") -> tuple[str, str]:
    p = TextParser()
    p.feed(decode(raw, ctype))
    rest = p.rawdata  # what the parser could not finish, before close() drops it
    p.close()
    if re.match(r"<[!?/a-zA-Z]", rest):
        sys.exit(f"error: a tag or comment never closes ({rest[:40]!r}), so "
                 f"{len(rest)} character(s) are lost; read the page another way")
    if p.skip:
        sys.exit("error: a skipped tag (script, nav, footer, ...) never closes, "
                 "so the text after it is lost; read the page another way")
    return html.unescape(p.title).strip(), p.text()


def pdf_to_text(path: Path) -> str:
    r = subprocess.run(["swift", str(PDFTEXT), str(path)], capture_output=True,
                       text=True, timeout=600)
    if r.returncode != 0:
        sys.exit(f"pdftext failed: {r.stderr.strip()[:300]}")
    if r.stderr.strip():
        print(r.stderr.strip()[:2000], file=sys.stderr)  # pages with no text
    return r.stdout


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("url", nargs="?")
    ap.add_argument("--file", help="read a saved HTML or PDF file instead of fetching")
    ap.add_argument("--save", help="directory for downloaded bytes (needed for PDFs)")
    ap.add_argument("--max-chars", type=int, default=0, help="truncate output (0 = no limit)")
    a = ap.parse_args()
    if not a.url and not a.file:
        ap.print_usage()
        return 2

    if a.file:
        path = Path(a.file)
        body = path.read_bytes()
        status, final, ctype = "file", str(path), "pdf" if body[:5] == b"%PDF-" else "text/html"
    else:
        req = urllib.request.Request(a.url, headers={"User-Agent": UA, "Accept": "*/*"})
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                body = resp.read()
                status, final = resp.status, resp.geturl()
                ctype = resp.headers.get("Content-Type", "")
        except urllib.error.HTTPError as e:
            print(f"status: {e.code}\nurl: {a.url}\nerror: {e.reason}")
            return 1
        path = None
        if a.save:
            d = Path(a.save)
            d.mkdir(parents=True, exist_ok=True)
            ext = ".pdf" if body[:5] == b"%PDF-" else ".html"
            path = d / (hashlib.sha1(a.url.encode()).hexdigest()[:12] + ext)
            path.write_bytes(body)

    is_pdf = body[:5] == b"%PDF-" or "pdf" in ctype
    print(f"status: {status}\nurl: {final}\ncontent-type: {ctype}")
    if is_pdf:
        if path is None:
            print("error: PDF needs --save DIR so the text tool can read the file")
            return 1
        title, text = "", pdf_to_text(path)
    else:
        title, text = html_to_text(body, ctype)
    print(f"title: {title}\nchars: {len(text)}\n---")
    print(text[: a.max_chars] if a.max_chars else text)
    # pdftext.swift prints page markers even when a PDF has no text, so the
    # emptiness test must ignore them.
    content = PDF_MARKER_RE.sub("", text) if is_pdf else text
    if not content.strip():
        print("error: no text found", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
