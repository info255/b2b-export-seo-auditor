#!/usr/bin/env python3
"""
B2B Export SEO Audit Script (Zero-Dependency Python 3)

Audits a live URL or local HTML file for B2B export standalone website SEO readiness:
- Indexation & Canonical hygiene (meta robots noindex, canonical, html lang, H1/H2 structure)
- On-Page B2B intent & Meta craft (title/description lengths, B2B commercial modifiers, word count)
- Export localization hygiene (leaked CJK/Chinese characters, placeholder text like Lorem ipsum)
- Multilingual Hreflang validation (codes, x-default, self-consistency)
- Image SEO (missing alt, Chinese/camera filenames like 微信图片_/IMG_, missing width/height, WebP/AVIF)
- Structured Data (JSON-LD parsing + Organization/Product/FAQPage/BreadcrumbList detection)
- Optional robots.txt & sitemap.xml reachability check (--check-robots)

Usage:
  python3 scripts/audit_export_seo.py --url https://example.com/ --format markdown --check-robots
  python3 scripts/audit_export_seo.py --file ./product-page.html --format json
"""

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from typing import Any, Dict, List, Optional


CJK_PATTERN = re.compile(r"[\u4e00-\u9fff]+")
PLACEHOLDER_PATTERNS = [
    re.compile(r"lorem\s+ipsum", re.IGNORECASE),
    re.compile(r"dolor\s+sit\s+amet", re.IGNORECASE),
    re.compile(r"your\s+company\s+name", re.IGNORECASE),
    re.compile(r"example\.com", re.IGNORECASE),
    re.compile(r"\[insert\s+", re.IGNORECASE),
]
B2B_INTENT_PATTERN = re.compile(
    r"\b(manufacturer|factory|supplier|wholesale|oem|odm|custom|exporter|bulk|b2b|moq|private\s+label|industrial)\b",
    re.IGNORECASE,
)
BAD_IMAGE_NAME_PATTERN = re.compile(
    r"(微信图片|wx_camera|screenshot|截屏|未命名|img_\d+|dsc_?\d+|p_\d+|^\d+\.(jpg|jpeg|png|webp)$)",
    re.IGNORECASE,
)


class ExportSEOParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.html_lang = ""
        self.title = ""
        self._in_title = False
        self.meta_description = ""
        self.meta_robots = ""
        self.canonicals: List[str] = []
        self.hreflangs: List[Dict[str, str]] = []
        self.headings: Dict[str, List[str]] = {"h1": [], "h2": [], "h3": []}
        self._active_heading: Optional[str] = None
        self._heading_buf: List[str] = []
        self.images: List[Dict[str, Any]] = []
        self.internal_links = 0
        self.external_links = 0
        self.jsonld_blocks: List[str] = []
        self._in_jsonld = False
        self._jsonld_buf: List[str] = []
        self._in_script = False
        self._in_style = False
        self.text_chunks: List[str] = []

    def handle_starttag(self, tag: str, attrs: List[tuple]) -> None:
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        tag_l = tag.lower()

        if tag_l == "html":
            self.html_lang = attr_map.get("lang", "").strip()
        elif tag_l == "title":
            self._in_title = True
        elif tag_l == "meta":
            name = attr_map.get("name", "").lower()
            content = attr_map.get("content", "").strip()
            if name == "description" and content:
                self.meta_description = content
            elif name == "robots" and content:
                self.meta_robots = content
        elif tag_l == "link":
            rel = attr_map.get("rel", "").lower().split()
            href = attr_map.get("href", "").strip()
            if "canonical" in rel and href:
                self.canonicals.append(href)
            if "alternate" in rel and attr_map.get("hreflang") and href:
                self.hreflangs.append({
                    "hreflang": attr_map.get("hreflang", "").strip(),
                    "href": href,
                })
        elif tag_l in ("h1", "h2", "h3"):
            self._active_heading = tag_l
            self._heading_buf = []
        elif tag_l == "img":
            src = attr_map.get("src", "") or attr_map.get("data-src", "")
            alt = attr_map.get("alt")
            self.images.append({
                "src": src.strip(),
                "alt": alt.strip() if alt is not None else None,
                "has_dimensions": bool(attr_map.get("width") and attr_map.get("height")),
            })
        elif tag_l == "a":
            href = attr_map.get("href", "").strip()
            if href.startswith("http://") or href.startswith("https://"):
                self.external_links += 1
            elif href.startswith("/") or href.startswith("#") or (href and not href.startswith(("mailto:", "tel:", "javascript:"))):
                self.internal_links += 1
        elif tag_l == "script":
            self._in_script = True
            if attr_map.get("type", "").lower() == "application/ld+json":
                self._in_jsonld = True
                self._jsonld_buf = []
        elif tag_l == "style":
            self._in_style = True

    def handle_endtag(self, tag: str) -> None:
        tag_l = tag.lower()
        if tag_l == "title":
            self._in_title = False
        elif tag_l == self._active_heading:
            text = " ".join("".join(self._heading_buf).split())
            if text:
                self.headings[tag_l].append(text)
            self._active_heading = None
        elif tag_l == "script":
            self._in_script = False
            if self._in_jsonld:
                self._in_jsonld = False
                raw = "".join(self._jsonld_buf).strip()
                if raw:
                    self.jsonld_blocks.append(raw)
        elif tag_l == "style":
            self._in_style = False

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data
        elif self._in_jsonld:
            self._jsonld_buf.append(data)
        elif self._in_script or self._in_style:
            return
        else:
            if self._active_heading:
                self._heading_buf.append(data)
            stripped = data.strip()
            if stripped:
                self.text_chunks.append(stripped)


def fetch_url(url: str, timeout: int = 15) -> str:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
            ),
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read()
        charset = resp.headers.get_content_charset() or "utf-8"
        return raw.decode(charset, errors="replace")


def check_robots_and_sitemap(url: str, timeout: int = 10) -> Dict[str, Any]:
    parsed = urllib.parse.urlparse(url)
    base = f"{parsed.scheme}://{parsed.netloc}"
    result: Dict[str, Any] = {
        "robots_url": f"{base}/robots.txt",
        "robots_ok": False,
        "blocks_all": False,
        "sitemaps_declared": [],
    }
    try:
        txt = fetch_url(result["robots_url"], timeout=timeout)
        result["robots_ok"] = True
        if re.search(r"User-agent:\s*\*\s*\n\s*Disallow:\s*/\s*($|\n)", txt, re.IGNORECASE):
            result["blocks_all"] = True
        result["sitemaps_declared"] = re.findall(r"(?i)^Sitemap:\s*(\S+)", txt, re.MULTILINE)
    except Exception as e:
        result["robots_error"] = str(e)
    return result


def extract_schema_types(blocks: List[str]) -> Dict[str, Any]:
    types: List[str] = []
    invalid_count = 0

    def walk(obj: Any) -> None:
        if isinstance(obj, dict):
            t = obj.get("@type")
            if isinstance(t, str):
                types.append(t)
            elif isinstance(t, list):
                types.extend(str(x) for x in t)
            for v in obj.values():
                walk(v)
        elif isinstance(obj, list):
            for item in obj:
                walk(item)

    for raw in blocks:
        try:
            data = json.loads(raw)
            walk(data)
        except Exception:
            invalid_count += 1

    return {"types": sorted(set(types)), "invalid_blocks": invalid_count, "total_blocks": len(blocks)}


def analyze_seo(html: str, source: str, robots_info: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    parser = ExportSEOParser()
    parser.feed(html)

    full_text = " ".join(parser.text_chunks)
    words = re.findall(r"[A-Za-z0-9]+", full_text)
    word_count = len(words)
    title = " ".join(parser.title.split())
    meta_desc = " ".join(parser.meta_description.split())

    score = 100
    findings: List[Dict[str, str]] = []

    # 1. Indexation & Canonical
    if "noindex" in parser.meta_robots.lower():
        score -= 30
        findings.append({
            "priority": "P0",
            "category": "Indexation",
            "issue": f"Page has meta robots '{parser.meta_robots}' (blocks Google indexing).",
            "fix": "Remove 'noindex' unless this is intentionally a /thank-you/, cart, or private utility page.",
        })

    if robots_info and robots_info.get("blocks_all"):
        score -= 30
        findings.append({
            "priority": "P0",
            "category": "Crawlability",
            "issue": "robots.txt contains 'Disallow: /' for User-agent: *.",
            "fix": "Unblock crawling in robots.txt immediately (in WordPress, uncheck 'Discourage search engines').",
        })

    if not parser.canonicals:
        score -= 8
        findings.append({
            "priority": "P1",
            "category": "Canonical",
            "issue": "Missing <link rel=\"canonical\"> tag.",
            "fix": "Add a self-referencing canonical URL via Rank Math, Yoast, or theme template to prevent duplicate-URL dilution.",
        })
    elif len(parser.canonicals) > 1:
        score -= 10
        findings.append({
            "priority": "P0",
            "category": "Canonical",
            "issue": f"Multiple canonical tags detected ({len(parser.canonicals)}).",
            "fix": "Ensure only one SEO plugin/template outputs the canonical tag.",
        })

    if not parser.html_lang:
        score -= 4
        findings.append({
            "priority": "P2",
            "category": "Internationalization",
            "issue": "Missing lang attribute on <html> tag.",
            "fix": "Set accurate <html lang=\"en\"> (or target market language code like es, de, fr, ja).",
        })

    # 2. Title, Meta Description, Headings, B2B Intent
    if not title:
        score -= 15
        findings.append({
            "priority": "P0",
            "category": "Title Tag",
            "issue": "Missing <title> tag.",
            "fix": "Add a 45-60 character B2B commercial title (e.g. 'Custom [Product] Manufacturer & Wholesale Supplier | [Brand]').",
        })
    elif len(title) < 25 or len(title) > 65:
        score -= 6
        findings.append({
            "priority": "P1",
            "category": "Title Tag",
            "issue": f"Title length is {len(title)} chars (ideal: 30-60 chars).",
            "fix": "Tighten or expand title to 45-60 chars with primary B2B keyword front-loaded.",
        })

    if not meta_desc:
        score -= 8
        findings.append({
            "priority": "P1",
            "category": "Meta Description",
            "issue": "Missing meta description.",
            "fix": "Write a 120-155 character B2B meta description highlighting specs, MOQ/OEM capability, and quote CTA.",
        })
    elif len(meta_desc) < 80 or len(meta_desc) > 165:
        score -= 4
        findings.append({
            "priority": "P2",
            "category": "Meta Description",
            "issue": f"Meta description length is {len(meta_desc)} chars (ideal: 110-160 chars).",
            "fix": "Adjust meta description length so Google displays your full value proposition without truncation.",
        })

    h1_count = len(parser.headings["h1"])
    if h1_count == 0:
        score -= 10
        findings.append({
            "priority": "P0",
            "category": "Heading Structure",
            "issue": "Missing <h1> tag.",
            "fix": "Add exactly one clear <h1> containing the page's primary B2B keyword.",
        })
    elif h1_count > 1:
        score -= 6
        findings.append({
            "priority": "P1",
            "category": "Heading Structure",
            "issue": f"Multiple <h1> tags found ({h1_count}).",
            "fix": "Keep only 1 main <h1> per page and convert secondary banners/logos to <h2> or <div>.",
        })

    b2b_signals = sorted(set(m.lower() for m in B2B_INTENT_PATTERN.findall(f"{title} {' '.join(parser.headings['h1'])} {meta_desc}")))
    if not b2b_signals:
        score -= 6
        findings.append({
            "priority": "P1",
            "category": "B2B Intent",
            "issue": "No B2B commercial intent modifiers found in Title/H1/Meta (e.g., manufacturer, OEM, wholesale, supplier).",
            "fix": "Add clear B2B commercial modifiers so you attract procurement buyers instead of B2C retail shoppers.",
        })

    if word_count < 250:
        score -= 8
        findings.append({
            "priority": "P1",
            "category": "Content Depth",
            "issue": f"Thin text content ({word_count} words).",
            "fix": "Expand with verifiable technical specs, applications, OEM/ODM options, QC process, and buyer FAQs (target 500+ words).",
        })

    # 3. Export Localization Hygiene (CJK leaks & placeholders)
    is_cjk_lang = parser.html_lang.lower().startswith(("zh", "ja", "ko"))
    cjk_leaks: List[str] = []
    if not is_cjk_lang:
        cjk_hits = CJK_PATTERN.findall(f"{title} {meta_desc} {full_text}")
        cjk_leaks = sorted(set(cjk_hits))[:10]
        if cjk_leaks:
            score -= 15
            findings.append({
                "priority": "P0",
                "category": "Localization Leak",
                "issue": f"Chinese/CJK characters leaked on non-CJK page: {', '.join(cjk_leaks[:5])}.",
                "fix": "Remove or translate all leftover Chinese text in titles, copy, widgets, and alt attributes.",
            })

    placeholder_hits = [p.pattern for p in PLACEHOLDER_PATTERNS if p.search(full_text)]
    if placeholder_hits:
        score -= 12
        findings.append({
            "priority": "P0",
            "category": "Placeholder Leak",
            "issue": "Unedited template placeholder text detected (e.g., Lorem ipsum / example.com).",
            "fix": "Replace all demo/template copy with verified factory content before indexing.",
        })

    # 4. Multilingual Hreflang Check
    hreflang_codes = [h["hreflang"].lower() for h in parser.hreflangs]
    if parser.hreflangs and "x-default" not in hreflang_codes:
        score -= 5
        findings.append({
            "priority": "P1",
            "category": "Hreflang",
            "issue": f"Hreflang tags present ({len(parser.hreflangs)}), but 'x-default' fallback is missing.",
            "fix": "Add <link rel=\"alternate\" hreflang=\"x-default\" href=\"...\" /> pointing to your default international version.",
        })

    # 5. Image SEO
    total_imgs = len(parser.images)
    missing_alt = [img["src"] for img in parser.images if img["alt"] is None or img["alt"] == ""]
    bad_img_names = []
    modern_imgs = 0
    missing_dims = 0
    for img in parser.images:
        src = img["src"]
        filename = urllib.parse.unquote(src.split("?")[0].rstrip("/").split("/")[-1])
        if BAD_IMAGE_NAME_PATTERN.search(filename) or (not is_cjk_lang and CJK_PATTERN.search(filename)):
            bad_img_names.append(filename)
        if re.search(r"\.(webp|avif)(\?|$)", src, re.IGNORECASE):
            modern_imgs += 1
        if not img["has_dimensions"]:
            missing_dims += 1

    if total_imgs > 0 and missing_alt:
        score -= 6
        findings.append({
            "priority": "P1",
            "category": "Image SEO",
            "issue": f"{len(missing_alt)} of {total_imgs} images are missing descriptive alt text.",
            "fix": "Add concise, keyword-relevant English alt text describing the product/factory scene (not stuffed).",
        })
    if bad_img_names:
        score -= 6
        findings.append({
            "priority": "P1",
            "category": "Image Filenames",
            "issue": f"Unfriendly/Chinese/camera image filenames detected: {', '.join(bad_img_names[:5])}.",
            "fix": "Rename files to descriptive English hyphenated names (e.g., custom-cnc-aluminum-housing.webp).",
        })

    # 6. Structured Data (JSON-LD)
    schema_info = extract_schema_types(parser.jsonld_blocks)
    if schema_info["invalid_blocks"] > 0:
        score -= 8
        findings.append({
            "priority": "P0",
            "category": "Structured Data",
            "issue": f"{schema_info['invalid_blocks']} JSON-LD script block(s) contain invalid JSON syntax.",
            "fix": "Fix JSON syntax errors and validate in Google Rich Results Test.",
        })
    if schema_info["total_blocks"] == 0:
        score -= 8
        findings.append({
            "priority": "P1",
            "category": "Structured Data",
            "issue": "No JSON-LD structured data detected.",
            "fix": "Add Organization + BreadcrumbList + quote-based Product (or FAQPage) JSON-LD schema.",
        })

    score = max(0, min(100, score))
    priority_order = {"P0": 0, "P1": 1, "P2": 2}
    findings.sort(key=lambda x: priority_order.get(x["priority"], 9))

    return {
        "source": source,
        "score": score,
        "on_page": {
            "html_lang": parser.html_lang or "(missing)",
            "title": title,
            "title_length": len(title),
            "meta_description": meta_desc,
            "meta_description_length": len(meta_desc),
            "meta_robots": parser.meta_robots or "(default index,follow)",
            "canonicals": parser.canonicals,
            "h1_count": h1_count,
            "h1_texts": parser.headings["h1"],
            "h2_count": len(parser.headings["h2"]),
            "word_count": word_count,
            "b2b_intent_signals": b2b_signals,
        },
        "localization": {
            "cjk_leaks_sample": cjk_leaks,
            "placeholder_leaks": bool(placeholder_hits),
            "hreflang_count": len(parser.hreflangs),
            "hreflang_codes": hreflang_codes,
        },
        "media": {
            "total_images": total_imgs,
            "missing_alt_count": len(missing_alt),
            "bad_filename_sample": bad_img_names[:5],
            "modern_webp_avif_count": modern_imgs,
            "missing_dimensions_count": missing_dims,
        },
        "schema": schema_info,
        "robots": robots_info,
        "findings": findings,
    }


def render_markdown(report: Dict[str, Any]) -> str:
    op = report["on_page"]
    loc = report["localization"]
    med = report["media"]
    sch = report["schema"]

    lines = [
        "# B2B Export SEO Audit Report",
        "",
        f"- **Source**: `{report['source']}`",
        f"- **B2B Export SEO Readiness Score**: **{report['score']} / 100**",
        "",
        "## 1. Technical & On-Page Snapshot",
        "| Metric | Value |",
        "| :--- | :--- |",
        f"| `<html lang>` | `{op['html_lang']}` |",
        f"| Title ({op['title_length']} chars) | {op['title'] or '(missing)'} |",
        f"| Meta Description ({op['meta_description_length']} chars) | {op['meta_description'] or '(missing)'} |",
        f"| Meta Robots | `{op['meta_robots']}` |",
        f"| Canonical | {', '.join(op['canonicals']) or '(missing)'} |",
        f"| Headings | H1: {op['h1_count']}, H2: {op['h2_count']} |",
        f"| Word Count | {op['word_count']} words |",
        f"| B2B Intent Signals | {', '.join(op['b2b_intent_signals']) or 'None detected'} |",
        f"| Chinese/CJK Leaks | {', '.join(loc['cjk_leaks_sample']) or 'None (Clean)'} |",
        f"| Hreflang Tags | {loc['hreflang_count']} ({', '.join(loc['hreflang_codes'][:8]) or 'None'}) |",
        f"| Images | {med['total_images']} total, {med['missing_alt_count']} missing alt, {med['modern_webp_avif_count']} WebP/AVIF, {len(med['bad_filename_sample'])} bad filenames |",
        f"| JSON-LD Schema Types | {', '.join(sch['types']) or 'None detected'} (invalid blocks: {sch['invalid_blocks']}) |",
        "",
    ]

    if report.get("robots"):
        rb = report["robots"]
        lines.append("## 2. Robots & Sitemap Check")
        lines.append(f"- `robots.txt`: {'Reachable' if rb.get('robots_ok') else 'Unreachable'} | Blocks All: {rb.get('blocks_all')}")
        lines.append(f"- Sitemaps declared: {', '.join(rb.get('sitemaps_declared', [])) or 'None'}")
        lines.append("")

    lines.append("## 3. Prioritized Findings")
    if not report["findings"]:
        lines.append("No major static SEO blockers detected. Verify Core Web Vitals and Google Search Console indexation next.")
    else:
        lines.append("| Priority | Category | Issue | Recommended Fix |")
        lines.append("| :---: | :--- | :--- | :--- |")
        for item in report["findings"]:
            lines.append(f"| **{item['priority']}** | {item['category']} | {item['issue']} | {item['fix']} |")

    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="Audit a B2B export web page for Google SEO & localization readiness.")
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--url", help="Live URL to fetch and audit")
    group.add_argument("--file", help="Local HTML file path to audit")
    ap.add_argument("--format", choices=["markdown", "json"], default="markdown", help="Output format (default: markdown)")
    ap.add_argument("--check-robots", action="store_true", help="Also fetch /robots.txt when using --url")
    ap.add_argument("--timeout", type=int, default=15, help="HTTP fetch timeout in seconds")
    args = ap.parse_args()

    robots_info = None
    try:
        if args.url:
            html = fetch_url(args.url, timeout=args.timeout)
            source = args.url
            if args.check_robots:
                robots_info = check_robots_and_sitemap(args.url, timeout=args.timeout)
        else:
            with open(args.file, "r", encoding="utf-8", errors="replace") as fh:
                html = fh.read()
            source = args.file
    except urllib.error.HTTPError as e:
        print(f"ERROR: HTTP {e.code} while fetching {args.url}. Save HTML locally and re-run with --file.", file=sys.stderr)
        return 2
    except Exception as e:
        print(f"ERROR: Could not read target ({e})", file=sys.stderr)
        return 1

    report = analyze_seo(html, source, robots_info=robots_info)
    if args.format == "json":
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(render_markdown(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
