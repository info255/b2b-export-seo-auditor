---
name: b2b-export-seo-auditor
description: Audit, diagnose, and optimize B2B export & manufacturing standalone websites for Google SEO and AI search (GEO) — including B2B buyer-intent keyword mapping, Chinese/Chinglish residual leak detection, multilingual hreflang & canonical hygiene, B2B quote-based JSON-LD Schema (Organization/Product/FAQPage/BreadcrumbList), image SEO, and indexation checks. Make sure to use this skill whenever the user asks to audit an export website's SEO, improve Google rankings for a factory/wholesale/OEM site, fix multilingual hreflang or canonical issues, plan B2B product/category keywords, write B2B Schema markup, or troubleshoot why an export site isn't getting Google traffic.
---

# B2B Export SEO Auditor

A practical, factory-ready SEO & GEO (Generative Engine Optimization) workflow designed specifically for **B2B export & manufacturing standalone websites** (WordPress / Elementor / WooCommerce / Rank Math / Yoast / TranslatePress / WPML / Shopify B2B / Webflow / Custom HTML).

Generic SEO checklists miss the exact failure modes that quietly kill B2B export rankings:
- **Chinese residual leaks** (`中文字符`, `微信图片_`, unedited template text) in titles, alt tags, URLs, or visible copy
- **Missing B2B commercial intent** (targeting B2C retail terms instead of `manufacturer`, `wholesale`, `OEM/ODM`, `supplier`, `custom`)
- **Keyword cannibalization** between product pages, category pages, and blog posts
- **Multilingual hreflang & canonical conflicts** (especially auto-translated thin pages and broken `x-default` tags)
- **Broken or e-commerce-only Product Schema** (missing quote-based B2B `Organization`, `Product`, `FAQPage`, and `BreadcrumbList` markup)

## Bundled Resources

Read only the reference files needed for the user's current task:
- `scripts/audit_export_seo.py` — Zero-dependency Python 3 diagnostic script. Audits any live URL or local HTML file across 6 B2B export SEO dimensions and outputs a 0–100 score with prioritized P0/P1/P2 fixes.
- `references/b2b-keyword-and-page-mapping.md` — B2B buyer-intent keyword taxonomy, 1-keyword-cluster-to-1-URL ownership matrix, and anti-cannibalization rules.
- `references/multilingual-and-hreflang-seo.md` — URL architecture for multilingual export sites, hreflang reciprocal & `x-default` validation, and TranslatePress/WPML machine-translation bloat safeguards.
- `references/b2b-schema-templates.md` — Copy-paste JSON-LD templates tailored for B2B manufacturers (`Organization`, quote-based `Product` without fake prices, `FAQPage`, `BreadcrumbList`).

## Workflow

Execute these 5 phases in order. If the user is planning a brand-new site with no URL or HTML yet, start at Phase 2.

### Phase 1: Automated B2B Export SEO Scan

Run the bundled zero-dependency Python script against the target URL or local HTML file first to establish objective baseline facts:

```bash
python3 scripts/audit_export_seo.py --url "<TARGET_URL>" --format markdown
```

Or for a saved local HTML file (recommended if Cloudflare or WAF blocks automated requests):

```bash
python3 scripts/audit_export_seo.py --file "<LOCAL_HTML>" --format markdown
```

Optionally pass `--check-robots` with `--url` to also inspect `robots.txt` and `sitemap.xml` reachability.

Evaluate the 6 diagnostic dimensions:
1. **Indexation & Canonical Hygiene** — `<meta name="robots">` `noindex` traps, canonical presence & self-consistency, heading hierarchy (single H1, logical H2/H3).
2. **On-Page B2B Intent & Meta Craft** — Title length (30–60 chars), Meta Description (110–160 chars), B2B buyer modifiers (`manufacturer`, `supplier`, `OEM`, `ODM`, `wholesale`, `factory`, `custom`), and word count depth.
3. **Export Localization Hygiene** — Zero leaked CJK/Chinese characters in visible copy, meta tags, or image filenames; zero placeholder copy (`Lorem ipsum`, `example.com`, `Your Company`).
4. **Multilingual & Hreflang Integrity** — Valid BCP-47 `hreflang` codes, `x-default` presence, canonical vs. hreflang alignment.
5. **Image & Media SEO** — Missing `alt` attributes, raw camera/WeChat filenames (`IMG_`, `DSC`, `微信图片`), missing `width`/`height` (CLS risk), modern format usage (`webp`/`avif`).
6. **Structured Data (JSON-LD)** — Valid JSON-LD blocks and presence of B2B-relevant schemas (`Organization`, `Product`, `FAQPage`, `BreadcrumbList`).

### Phase 2: B2B Keyword & Page-Ownership Mapping

Read `references/b2b-keyword-and-page-mapping.md` when planning site structure, fixing ranking drops, or rewriting meta tags.

Enforce the **1 Primary Intent Cluster = 1 Canonical URL** rule:
- **Homepage** owns brand + core factory positioning (`[Core Product] Manufacturer & OEM Supplier`).
- **Category / Collection Pages** own broad plural wholesale terms (`wholesale custom aluminum enclosures`).
- **Product Pages** own specific model/SKU/material/spec terms (`IP67 die-cast aluminum enclosure 200x120mm`).
- **OEM / Solution Pages** own capability & industry terms (`custom CNC machining service for automotive`).
- **Blog / Buying Guides** own informational & comparison queries (`how to choose`, `vs`, `tolerance guide`, `MOQ & lead time`) — and link *upward* to Category and Product pages.

### Phase 3: Technical, Multilingual & Schema Fixes

Load `references/multilingual-and-hreflang-seo.md` and `references/b2b-schema-templates.md` as needed:
- Fix `noindex` leaks, broken canonicals, duplicate H1s, and `robots.txt` / sitemap mismatches first (P0).
- Eliminate every leaked CJK character, placeholder string, and unoptimized Chinese/camera image filename.
- Output ready-to-paste **JSON-LD Schema** tailored to the page type (never invent fake star ratings or fake e-commerce prices on quote-only B2B products).
- Verify multilingual pages have reciprocal `hreflang`, `x-default`, and translated meta tags (never leave Spanish/German/French pages with English titles or raw unedited machine-translated thin posts).

### Phase 4: On-Page Copy, Internal Linking & GEO Upgrade

Deliver copy-paste-ready rewrites for the target page:
1. **Optimized SEO Title & Meta Description** (with primary B2B keyword + clear value proposition + CTA cue).
2. **H1 / H2 / H3 Outline** that answers real procurement questions (specs, tolerances, MOQ, certifications, lead time, customization, QC process, packaging/shipping).
3. **Internal Link Plan**: 3–5 contextual links connecting Buying Guides -> Category Pages -> Product Pages -> OEM/Contact pages using natural descriptive anchors.
4. **GEO / AI Citation Readiness**: Include 1 concise, fact-dense specification table and 3–5 direct-answer Q&A pairs so Google AI Overviews, ChatGPT, and Perplexity can cite the page accurately.

### Phase 5: Structured Deliverable Output

ALWAYS organize the final SEO audit & optimization plan with these exact sections:

```markdown
# B2B Export SEO Audit & Optimization Plan — [Site / Page Name]

## 1. Executive Scorecard
- Overall Score: XX / 100 (if scanned)
- Top 3 Ranking Blockers (ranked by organic traffic impact)

## 2. Prioritized Fix Matrix (P0 / P1 / P2)
| Priority | Category | Issue | SEO Impact | Exact Fix |

## 3. On-Page SEO & Keyword Ownership Rewrite
- Target Primary Keyword & Secondary Modifiers
- Rewritten Title Tag & Meta Description
- Recommended H1 / H2 Structure

## 4. Technical, Multilingual & Schema Deliverables
- Canonical / Hreflang / Robots fixes
- Copy-Paste JSON-LD Schema (validated, no fabricated ratings/prices)

## 5. Internal Linking & 30-Day Execution Checklist
- Upward/lateral internal links to add
- Verification steps (Google Search Console URL Inspection, Rich Results Test, Sitemap resubmission)
```

## Guardrails

- **No fabricated claims or fake Schema**: Never invent `AggregateRating` reviews, fake `$0.00` prices, ISO/CE/UL certifications, or factory capacity stats. Use explicit `[PLACEHOLDER]` markers for unverified business facts.
- **No keyword stuffing**: Write natural English (or target buyer language) for real procurement managers and engineers — never repeat "China factory wholesale cheap OEM supplier" in titles or paragraphs.
- **Protect existing rankings**: Before changing any URL slug that already receives Google impressions or backlinks, require a 1-to-1 `301` redirect mapping and warn the user to verify in Google Search Console first.
