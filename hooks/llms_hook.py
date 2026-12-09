# Copyright 2026 The Bitol Contributors
# SPDX-License-Identifier: Apache-2.0
"""MkDocs post-build hook: make the built site readable by AI agents.

Publishes, next to the generated HTML:

- ``llms.txt`` — an index at the site root following https://llmstxt.org,
  with the heading and blockquote summary the format asks for, and one entry
  per page in the sitemap, so coverage tracks the site automatically.
- a Markdown twin for every source page, so ``/page.md`` resolves and an agent
  can fetch clean Markdown instead of parsing ~94% boilerplate.

Links in ``llms.txt`` are relative, so they stay correct under every
versioned prefix that ``mike`` publishes.
"""

from __future__ import annotations

import os
import re
import shutil
import xml.etree.ElementTree as ET

# Written once per site; the build does not try to infer a summary from content.
SUMMARY = (
    "> Bitol publishes open, machine-readable standards for data: the Open Data "
    "Contract Standard (ODCS), the Open Data Product Standard (ODPS), the Open "
    "Maturity Model Standard (OMMS) and the Open Observability Results Standard "
    "(OORS). Each standard is defined by a JSON Schema plus a specification."
)

_TITLE = re.compile(r"<title>(.*?)</title>", re.IGNORECASE | re.DOTALL)
_SKIP_MD = {"llms.txt"}


def _base_path(site_url: str) -> str:
    """The site's own path prefix, e.g. 'open-data-contract-standard/'."""
    m = re.match(r"^https?://[^/]+/?(.*)$", site_url or "")
    return (m.group(1) if m else "").strip("/") + "/" if (m and m.group(1).strip("/")) else ""


def _page_urls(site_dir: str, base_path: str) -> list[str]:
    """Return site-relative page paths (e.g. 'fundamentals/') from the sitemap."""
    sitemap = os.path.join(site_dir, "sitemap.xml")
    if not os.path.exists(sitemap):
        return []
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    try:
        root = ET.parse(sitemap).getroot()
    except ET.ParseError:
        return []
    urls = [el.text.strip() for el in root.findall(".//s:loc", ns) if el.text]
    paths = []
    for url in urls:
        # Strip scheme://host, then the site's own repo prefix, then any mike
        # version prefix (/latest/, /v3.2.0/).
        m = re.match(r"^https?://[^/]+/(.*)$", url)
        path = m.group(1) if m else url.lstrip("/")
        if base_path and path.startswith(base_path):
            path = path[len(base_path):]
        path = re.sub(r"^(latest|v[0-9]+\.[0-9]+\.[0-9]+)/", "", path)
        paths.append(path)
    return paths


def _title_of(site_dir: str, path: str) -> str | None:
    candidate = os.path.join(site_dir, path, "index.html")
    if not os.path.isfile(candidate):
        candidate = os.path.join(site_dir, path)
    if not os.path.isfile(candidate):
        return None
    try:
        with open(candidate, encoding="utf-8", errors="ignore") as fh:
            head = fh.read(8192)
    except OSError:
        return None
    m = _TITLE.search(head)
    if not m:
        return None
    # Material titles read "Page - Site"; keep the page part only.
    title = re.sub(r"\s+", " ", m.group(1)).strip()
    return title.split(" - ")[0].strip() or None


def _write_llms_txt(site_dir: str, site_name: str, paths: list[str]) -> None:
    lines = [f"# {site_name}", "", SUMMARY, "", "## Documentation", ""]
    for path in paths:
        title = _title_of(site_dir, path) or path.rstrip("/") or "Home"
        lines.append(f"- [{title}]({path or './'})")
    lines += ["", "## Optional", "", "- [Sitemap](sitemap.xml)", ""]
    with open(os.path.join(site_dir, "llms.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))


def _write_markdown_twins(site_dir: str, docs_dir: str) -> int:
    """Copy each source page into the site as <page>.md and <page>/index.md."""
    written = 0
    for root, _dirs, files in os.walk(docs_dir):
        for name in files:
            if not name.endswith(".md") or name in _SKIP_MD:
                continue
            src = os.path.join(root, name)
            rel = os.path.relpath(src, docs_dir)
            base = rel[: -len(".md")]  # e.g. 'fundamentals' or 'examples/foo'
            # MkDocs serves README.md at the directory root, so twin it as index.md.
            if os.path.basename(base) == "README":
                base = os.path.dirname(base)
                rel = os.path.join(base, "index.md") if base else "index.md"
            targets = (rel, os.path.join(base, "index.md") if base else "index.md")
            for target in set(targets):
                dest = os.path.join(site_dir, target)
                os.makedirs(os.path.dirname(dest) or site_dir, exist_ok=True)
                shutil.copyfile(src, dest)
                written += 1
    return written


def on_post_build(config, **_kwargs):  # MkDocs >= 1.4 passes the config
    site_dir = config["site_dir"]
    docs_dir = config["docs_dir"]
    site_name = config.get("site_name") or "Bitol"

    paths = _page_urls(site_dir, _base_path(config.get("site_url")))
    _write_llms_txt(site_dir, site_name, paths)
    twins = _write_markdown_twins(site_dir, docs_dir)
    print(f"[llms] wrote llms.txt covering {len(paths)} pages and {twins} Markdown twins")
