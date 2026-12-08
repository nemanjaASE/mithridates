"""Build the GitHub Pages site: one page that lists the slides of every demo.

    python scripts/pages.py [--out _site]

A demo is listed when it has a PDF in `docs/slides/`; the number and the title come from
the write-up its README links to. The PDFs are copied next to the page, so a browser
opens them in its own viewer. .github/workflows/pages.yml runs this on every push to main
and publishes the folder; nothing here is committed.
"""
from __future__ import annotations

import argparse
import html
import os
import re
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WRITEUP_LINK = re.compile(r"docs/writeups/(\d{2}-[\w-]+\.md)")
WRITEUP_TITLE = re.compile(r"^#\s+(\d{2})\s+[—-]+\s+(.+)$")


@dataclass(frozen=True)
class Deck:
    demo: str
    number: str
    title: str
    pdf: Path
    writeup: str | None


def repo_url() -> str:
    """The repository on GitHub: from the Actions environment, or the upstream one."""
    server = os.environ.get("GITHUB_SERVER_URL", "https://github.com")
    repo = os.environ.get("GITHUB_REPOSITORY", "nemanjaASE/mithridates")
    return f"{server}/{repo}"


def find_decks() -> list[Deck]:
    decks = []
    for demo in sorted((ROOT / "demos").glob("*-demo")):
        pdfs = sorted((demo / "docs" / "slides").glob("*.pdf"))
        if not pdfs:
            continue
        number, title, writeup = "", demo.name, None
        readme = demo / "README.md"
        link = WRITEUP_LINK.search(readme.read_text(encoding="utf-8")) if readme.exists() else None
        if link:
            writeup = link.group(1)
            path = ROOT / "docs" / "writeups" / writeup
            first = path.read_text(encoding="utf-8").splitlines()[0] if path.exists() else ""
            heading = WRITEUP_TITLE.match(first)
            if heading:
                number, title = heading.group(1), heading.group(2).strip()
        for pdf in pdfs:
            decks.append(Deck(demo.name, number, title, pdf, writeup))
    return sorted(decks, key=lambda d: (d.number or "99", d.demo))


def card(deck: Deck, repo: str) -> str:
    e = html.escape
    blob = f"{repo}/blob/main"
    links = [f'<a class="primary" href="{e(deck.demo)}/{e(deck.pdf.name)}">Open the slides</a>']
    if deck.writeup:
        links.append(f'<a href="{blob}/docs/writeups/{e(deck.writeup)}">Write-up</a>')
    links.append(f'<a href="{blob}/demos/{e(deck.demo)}/README.md">Run the demo</a>')
    size = deck.pdf.stat().st_size / 1_000_000
    return f"""      <li class="deck">
        <span class="number">{e(deck.number or "··")}</span>
        <div>
          <h2>{e(deck.title)}</h2>
          <p class="meta"><code>{e(deck.demo)}</code> · PDF, {size:.1f} MB</p>
          <p class="links">{" ".join(links)}</p>
        </div>
      </li>"""


PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Mithridates slides</title>
  <meta name="description" content="Slides for the Mithridates demos: deliberately vulnerable services for teaching security, each with its exploit and its fix.">
  <link rel="icon" href="logo.svg" type="image/svg+xml">
  <style>
    :root {{
      --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0;
      --card: #f6f8fa; --accent: #0a7ea4; --accent-fg: #ffffff;
    }}
    @media (prefers-color-scheme: dark) {{
      :root {{
        --bg: #0d1117; --fg: #f0f6fc; --muted: #9198a1; --line: #3d444d;
        --card: #151b23; --accent: #4cb3d4; --accent-fg: #0d1117;
      }}
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0; background: var(--bg); color: var(--fg);
      font: 16px/1.55 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
    }}
    main {{ max-width: 760px; margin: 0 auto; padding: 56px 16px 40px; }}
    header {{ text-align: center; margin-bottom: 40px; }}
    header img {{ width: 96px; height: 96px; }}
    h1 {{
      margin: 8px 0 4px; font: 400 40px/1.1 Georgia, "Times New Roman", serif;
      letter-spacing: .18em; text-transform: uppercase;
    }}
    header p {{ margin: 0 auto; max-width: 560px; color: var(--muted); }}
    ul {{ list-style: none; margin: 0; padding: 0; display: grid; gap: 16px; }}
    .deck {{
      display: flex; gap: 20px; align-items: flex-start; padding: 20px 22px;
      background: var(--card); border: 1px solid var(--line); border-radius: 10px;
    }}
    .number {{
      font: 400 34px/1 Georgia, "Times New Roman", serif; color: var(--muted);
      min-width: 2ch; padding-top: 2px;
    }}
    h2 {{ margin: 0 0 2px; font-size: 19px; line-height: 1.35; }}
    .meta {{ margin: 0 0 14px; color: var(--muted); font-size: 14px; }}
    code {{ font: 13px/1 ui-monospace, SFMono-Regular, Consolas, monospace; }}
    .links {{ margin: 0; display: flex; flex-wrap: wrap; gap: 8px 18px; align-items: center; }}
    a {{ color: var(--accent); }}
    a.primary {{
      background: var(--accent); color: var(--accent-fg); text-decoration: none;
      padding: 7px 14px; border-radius: 6px; font-weight: 600;
    }}
    a.primary:hover {{ filter: brightness(1.1); }}
    footer {{
      margin-top: 40px; padding-top: 20px; border-top: 1px solid var(--line);
      color: var(--muted); font-size: 14px; text-align: center;
    }}
    @media (max-width: 480px) {{
      .deck {{ gap: 14px; padding: 16px; }}
      .number {{ font-size: 26px; }}
      h1 {{ font-size: 30px; }}
    }}
  </style>
</head>
<body>
  <main>
    <header>
      <img src="logo.svg" alt="">
      <h1>Mithridates</h1>
      <p>Slides for the demos. Each one walks through an attack on a deliberately
      vulnerable service and the fix that stops it.</p>
    </header>
    <ul>
{cards}
    </ul>
    <footer>
      The demos run locally in Docker: <a href="{repo}">{repo_name}</a>.<br>
      For teaching in an isolated local environment only.
    </footer>
  </main>
</body>
</html>
"""


def build(out: Path) -> list[Deck]:
    decks = find_decks()
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    for deck in decks:
        (out / deck.demo).mkdir(exist_ok=True)
        shutil.copy2(deck.pdf, out / deck.demo / deck.pdf.name)
    shutil.copy2(ROOT / "docs" / "assets" / "logo.svg", out / "logo.svg")
    (out / ".nojekyll").touch()  # serve the files as they are, without a Jekyll build
    repo = repo_url()
    page = PAGE.format(
        cards="\n".join(card(deck, repo) for deck in decks),
        repo=html.escape(repo),
        repo_name=html.escape(repo.removeprefix("https://github.com/")),
    )
    (out / "index.html").write_text(page, encoding="utf-8")
    return decks


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=ROOT / "_site", help="where to write the site")
    args = parser.parse_args()
    decks = build(args.out)
    if not decks:
        print("no demo has a PDF in docs/slides/", file=sys.stderr)
        return 1
    for deck in decks:
        print(f"  {deck.number or '--'}  {deck.demo}/{deck.pdf.name}")
    print(f"wrote {args.out} with {len(decks)} deck(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
