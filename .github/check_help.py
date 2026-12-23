"""Check the built site: every Help article is complete and every local link resolves.

usage: python check_help.py <built site folder>
"""
import json
import os
import re
import sys
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

SITE = "https://biossystem.github.io/writehawk"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids, self.links, self.count, self.bad_images = set(), [], {}, 0
        self.text = open(path, encoding="utf-8").read()
        self.feed(self.text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.count[tag] = self.count.get(tag, 0) + 1
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag in ("a", "link") and attrs.get("href"):
            self.links.append(attrs["href"])
        if tag == "img" and not (attrs.get("alt") and attrs.get("width") and attrs.get("height")):
            self.bad_images += 1


def main(root):
    pages = {}
    for base, _dirs, files in os.walk(root):
        for name in files:
            if name.endswith(".html"):
                path = os.path.join(base, name)
                pages[os.path.normpath(path)] = Page(path)
    problems = []
    for path, page in pages.items():
        for link in page.links:
            if link.startswith(SITE):
                target, folder = link[len(SITE) + 1:], root
            elif urlsplit(link).scheme:
                continue
            elif link.startswith("/writehawk/"):
                target, folder = link[len("/writehawk/"):], root
            else:
                target, folder = link, os.path.dirname(path)
            parts = urlsplit(target)
            goal = os.path.normpath(os.path.join(folder, unquote(parts.path))) if parts.path else path
            if os.path.isdir(goal):
                goal = os.path.join(goal, "index.html")
            if not os.path.isfile(goal):
                problems.append(f"{path}: dead link {link}")
            elif parts.fragment and goal in pages and parts.fragment not in pages[goal].ids:
                problems.append(f"{path}: no such section {link}")
    home = os.path.normpath(os.path.join(root, "help", "index.html"))
    articles = {p: g for p, g in pages.items()
                if os.path.dirname(p) == os.path.dirname(home) and p != home}
    listed = {a["name"] for a in json.load(open(os.path.join(root, "help", "search.json"),
                                                encoding="utf-8"))}
    sitemap = open(os.path.join(root, "sitemap.xml"), encoding="utf-8").read()
    titles = [re.search("<title>(.*?)</title>", g.text).group(1) for g in articles.values()]
    if len(set(titles)) != len(titles):
        problems.append("two articles share a title")
    for path, page in articles.items():
        name = os.path.basename(path)
        needs = {
            "one h1": page.count.get("h1") == 1,
            "role box": re.search(r'class="who"><b>Who can do this:</b> \S', page.text),
            "updated date": re.search(r'<time datetime="\d{4}-\d\d-\d\d">', page.text),
            "description": re.search(r'name="description" content="[^"]{20,}"', page.text),
            "breadcrumb": 'aria-label="Breadcrumb"' in page.text,
            "canonical address": f'rel="canonical" href="{SITE}/help/{name}"' in page.text,
            "image alt text and size": not page.bad_images,
            "search entry": name in listed,
            "place in the list": name in pages[home].links,
            "sitemap entry": f"{SITE}/help/{name}</loc><lastmod>20" in sitemap,
            "no dashes": not re.search("[\u2013\u2014]", page.text),
            "no template left over": "{{" not in page.text and "{%" not in page.text,
        }
        problems += [f"{name}: missing {need}" for need, ok in needs.items() if not ok]
        for block in re.findall(r'ld\+json">(.*?)</script>', page.text, re.S):
            json.loads(block)
    if len(articles) < 10:
        problems.append(f"only {len(articles)} articles found")
    print("\n".join(problems) or f"{len(articles)} articles, {len(pages)} pages, all links resolve")
    return 1 if problems else 0


sys.exit(main(sys.argv[1]))
