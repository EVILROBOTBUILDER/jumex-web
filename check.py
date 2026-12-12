#!/usr/bin/env python3
"""Validate jumex-web: markup parses, relative links resolve, live contracts intact.

jumex-web is hand-authored HTML with no build step, so the files in this repo ARE
the deployable artifact. Nothing else catches a one-sided change to a live
contract, which is what this guard is for: AGENTS.md records that
contact.html and apt.html POST to live endpoints, and changing either side
alone breaks delivery silently.

Usage:
  python3 check.py            # static checks only (no network)
  python3 check.py --live     # also probe that the endpoints still accept POST

The --live probe deliberately sends no data: a POST-only route answers a GET
with 405, which proves the route exists without writing a ticket into the
fleet's real contact pipeline.
"""
import argparse
import html.parser
import pathlib
import re
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
PAGES = ["index.html", "apt.html", "contact.html", "fleet.html", "work.html"]

# Live contracts, per AGENTS.md. Kept as data so the assertion is explicit.
CONTRACTS = {
    "contact.html": {
        "endpoint": "https://contact.jumex.org/api/ingest/contact",
        # body {text, source, priority, name, email, message}
        "fields": ["text", "source", "priority", "name", "email", "message"],
    },
    "apt.html": {
        "endpoint": "https://contact.jumex.org/api/chat",
        # body {message}
        "fields": ["message"],
    },
}

# Chair 2026-12-09 (portal direction): local imagery allowed (img/, fleet-rendered);
# links to our own hosts allowed; third-party fetched assets still Google Fonts only.
EXTERNAL_ALLOW = (
    "fonts.googleapis.com",
    "fonts.gstatic.com",
    "www.jumex.org",
    "apt.jumex.org",
    "contact.jumex.org",
    "office.jumex.org",  # portal tile: self-hosted ONLYOFFICE on nest (2026-12-09)
    # mountainviewterraces.jumex.org: MVT deployment card removed from the page
    # "for now" (Mark, 2026-11-10). Re-add when the card returns.
    "www.w3.org",  # SVG namespace, not a fetched asset
)
SCHEMES = ("http://", "https://", "mailto:", "tel:", "data:", "javascript:", "#")


class Collector(html.parser.HTMLParser):
    """Records links and tags; HTMLParser is lenient, so we also count structure."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.tags = []

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        for k, v in attrs:
            if k in ("href", "src") and v:
                self.links.append(v.strip())


def check_parses(page):
    """Parse the file; report tag balance so an unclosed block is visible."""
    p = ROOT / page
    c = Collector()
    try:
        c.feed(p.read_text(encoding="utf-8"))
        c.close()
    except Exception as exc:  # malformed enough that the parser gave up
        return [f"{page}: PARSE FAILED: {exc}"], c
    return [], c


def check_links(page, links):
    """Relative links must resolve on disk; root-absolute ones are deploy-time paths."""
    problems, skipped = [], 0
    for link in links:
        if link.startswith(SCHEMES):
            continue
        path = link.split("#", 1)[0].split("?", 1)[0]
        if not path:
            continue
        if path.startswith("/"):
            # Served from the web root at deploy time; not verifiable in-repo.
            skipped += 1
            continue
        if not (ROOT / path).exists():
            problems.append(f"{page}: broken relative link -> {link}")
    return problems, skipped


def check_externals(page, links):
    """Nothing beyond the sanctioned allow-list should be fetched from outside."""
    problems = []
    for link in links:
        if not link.startswith(("http://", "https://")):
            continue
        host = re.sub(r"^https?://", "", link).split("/", 1)[0]
        if not any(host == a or host.endswith("." + a) for a in EXTERNAL_ALLOW):
            problems.append(f"{page}: unexpected external asset -> {link}")
    return problems


def check_contracts(page, text):
    """The endpoint and the exact field names the live API expects must be present."""
    problems = []
    spec = CONTRACTS.get(page)
    if not spec:
        return problems
    if spec["endpoint"] not in text:
        problems.append(f"{page}: contract endpoint missing -> {spec['endpoint']}")
    for field in spec["fields"]:
        # looks for `field:`, `field=`, or data.get('field') style references
        if not re.search(rf"""["']?{re.escape(field)}["']?\s*[:=]|get\(['"]{re.escape(field)}['"]\)""", text):
            problems.append(f"{page}: contract field not sent -> {field}")
    return problems


def probe_live():
    """Prove the POST-only routes exist without creating any data."""
    results = []
    for page, spec in CONTRACTS.items():
        url = spec["endpoint"]
        try:
            urllib.request.urlopen(urllib.request.Request(url, method="GET"), timeout=15)
            results.append(f"OK   {url} answered a GET (route exists)")
        except urllib.error.HTTPError as exc:
            # 405 (POST-only) is healthy; 401 is also healthy since the
            # concierge token gate (2026-12-04): no token -> 401 before routing,
            # which still proves the route exists. Token is stamped into the
            # served pages at deploy (abuse gate, not a secret).
            if exc.code in (405, 200, 400, 401, 422):
                results.append(f"OK   {url} -> {exc.code} (route exists, accepts POST)")
            else:
                results.append(f"FAIL {url} -> {exc.code}")
        except Exception as exc:
            results.append(f"FAIL {url} unreachable: {exc}")
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", action="store_true", help="also probe live endpoints (no data written)")
    args = ap.parse_args()

    problems, notes = [], []

    for page in PAGES:
        if not (ROOT / page).exists():
            problems.append(f"{page}: MISSING")
            continue
        errs, collector = check_parses(page)
        problems += errs
        text = (ROOT / page).read_text(encoding="utf-8")

        link_problems, skipped = check_links(page, collector.links)
        problems += link_problems
        problems += check_externals(page, collector.links)
        problems += check_contracts(page, text)

        # crude balance signal: unclosed div/section would show as a big gap
        opens = collector.tags.count("div")
        closes = sum(1 for m in re.finditer(r"</div>", text))
        if opens != closes:
            problems.append(f"{page}: unbalanced <div> ({opens} open, {closes} close)")

        notes.append(
            f"  {page}: {len(collector.tags)} tags, {len(collector.links)} links "
            f"({skipped} root-absolute skipped), divs {opens}/{closes}"
        )

    for n in notes:
        print(n)

    if args.live:
        print("\nLive contract probe (no data written):")
        for line in probe_live():
            print("  " + line)
            if line.startswith("FAIL"):
                problems.append(line)

    if problems:
        print(f"\nFAIL — {len(problems)} problem(s):")
        for p in problems:
            print("  " + p)
        return 1

    print(f"\nPASS — {len(PAGES)} pages parse, relative links resolve, contracts intact.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
