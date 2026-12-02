"""Mirror a single static page (HTML + CSS + JS + images + fonts) for offline viewing.

Usage: python -I mirror_page.py <page_url> <out_dir>
"""
import re
import sys
import urllib.request
from pathlib import Path
from urllib.parse import urljoin, urlparse

UA = {"User-Agent": "Mozilla/5.0"}
ASSET_EXT = (".svg", ".webp", ".png", ".jpg", ".jpeg", ".gif", ".css", ".js", ".woff", ".woff2", ".ico")

# Matches src=/href= with double-quoted, single-quoted, or unquoted values (minified HTML).
ATTR_RE = re.compile(r'''(\s(?:src|href)=)("([^"]*)"|'([^']*)'|([^\s>]+))''')
CSS_URL_RE = re.compile(r'''url\((?!["']?data:)["']?([^"')]+)["']?\)''')
GTM_RE = re.compile(r"<script>\(function\(w,d,s,l,i\).*?GTM-[A-Z0-9]+'\);</script>", re.S)


def fetch(url: str) -> bytes:
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return r.read()


def is_asset(path: str) -> bool:
    return path.lower().endswith(ASSET_EXT)


def rewrite_link(href: str, page_url: str) -> str:
    """Point non-asset links at the live site so navigation from the offline copy still works."""
    if href.startswith(("#", "javascript:", "mailto:", "tel:")):
        return href
    return urljoin(page_url, href)


def save(out_dir: Path, site_path: str, data: bytes) -> None:
    dest = out_dir / site_path.lstrip("/")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)


def main(page_url: str, out_dir: Path) -> None:
    origin = f"{urlparse(page_url).scheme}://{urlparse(page_url).netloc}"
    html = fetch(page_url).decode("utf-8")
    html = GTM_RE.sub("", html)  # drop analytics tag

    assets: set[str] = set()

    def on_attr(m: re.Match) -> str:
        prefix, value = m.group(1), next(g for g in m.group(3, 4, 5) if g is not None)
        absolute = urljoin(page_url, value)
        if urlparse(absolute).netloc == urlparse(origin).netloc and is_asset(urlparse(absolute).path):
            local = urlparse(absolute).path.lstrip("/")
            assets.add(local)
            return f'{prefix}"{local}"'
        return f'{prefix}"{rewrite_link(value, page_url)}"'

    html = ATTR_RE.sub(on_attr, html)

    # Pull url(...) references out of each stylesheet (fonts, background images).
    for css_path in [a for a in assets if a.endswith(".css")]:
        for ref in CSS_URL_RE.findall(fetch(f"{origin}/{css_path}").decode("utf-8")):
            assets.add(urlparse(urljoin(f"{origin}/{css_path}", ref)).path.lstrip("/"))

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "index.html").write_text(html, encoding="utf-8")

    failed = []
    for path in sorted(assets):
        try:
            save(out_dir, path, fetch(f"{origin}/{path}"))
        except Exception as e:  # keep going; report at the end
            failed.append((path, e))
    print(f"saved index.html + {len(assets) - len(failed)}/{len(assets)} assets to {out_dir}")
    for path, e in failed:
        print(f"  FAILED {path}: {e}")


if __name__ == "__main__":
    main(sys.argv[1], Path(sys.argv[2]))
