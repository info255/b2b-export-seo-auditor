# b2b-export-seo-auditor

An Agent Skill for **B2B Export & Manufacturing Standalone Websites** (WordPress / Elementor / WooCommerce / Rank Math / Yoast / TranslatePress / WPML / Shopify B2B / Custom HTML) to diagnose and fix Google SEO & AI Search (GEO) issues specific to export factories.

专为**外贸独立站 / B2B 工厂官网**打造的 Google SEO & GEO 自动化体检与优化 Agent Skill：一键排查中文残留、微信图片命名、B2B 商业意图缺失、关键词自相残杀、多语种 Hreflang/Canonical 冲突与 B2B 询盘型 JSON-LD Schema。

---

## Why This Skill? / 为什么专为外贸独立站设计？

Generic SEO checklists overlook the exact issues that hold back B2B export websites on Google:
- **Chinese residual leaks** (`中文字符`, `微信图片_`, unedited template text) in titles, alt attributes, or image filenames
- **Missing B2B commercial intent** (targeting B2C retail terms instead of `manufacturer`, `wholesale`, `OEM/ODM`, `supplier`, `custom`)
- **Keyword cannibalization** between Homepage, Category pages, Product pages, and Blog posts
- **Multilingual hreflang & canonical conflicts** (missing `x-default`, cross-language canonical errors, machine-translation bloat)
- **Broken e-commerce Schema** (missing quote-based `Organization`, `Product`, `FAQPage`, and `BreadcrumbList` JSON-LD without fake `$0.00` prices)

---

## What's Inside / 目录结构

```text
b2b-export-seo-auditor/
├── SKILL.md                                     # Core 5-phase B2B export SEO & GEO workflow
├── scripts/
│   └── audit_export_seo.py                      # Zero-dependency Python 3 B2B SEO diagnostic script
└── references/
    ├── b2b-keyword-and-page-mapping.md          # B2B buyer-intent taxonomy & 1-cluster-1-URL ownership matrix
    ├── multilingual-and-hreflang-seo.md         # Subdirectory architecture, hreflang rules, TranslatePress/WPML guardrails
    └── b2b-schema-templates.md                  # Copy-paste JSON-LD templates (Organization, Quote-Based Product, FAQ, Breadcrumb)
```

---

## Installation / 安装方法

### Option 1: Install via `skills` CLI (Recommended)

```bash
npx skills add info255/b2b-export-seo-auditor
```

### Option 2: Clone directly into your skills directory

```bash
git clone https://github.com/info255/b2b-export-seo-auditor.git ~/.agents/skills/b2b-export-seo-auditor
```

Compatible with **Antigravity**, **Claude Code**, **Codex**, **Cursor**, and any Agent Skills-compatible client.

---

## Quick Start / 使用示例

### 1. Ask your AI agent directly

> "帮我全面体检一下我们外贸独立站 `https://example.com/products/cnc-aluminum-enclosure/` 的 Google SEO 问题，检查有没有中文残留、Hreflang 冲突、B2B 关键词意图缺失，并给我重写 Title/Meta 和 B2B Product Schema。"

> "Audit `https://example.com/` for B2B export SEO issues, map our category/product keywords to avoid cannibalization, and output valid Organization + Product JSON-LD."

### 2. Run the standalone diagnostic script

No `pip install` required (uses Python 3 standard library only):

```bash
# Audit a live URL + check robots.txt & sitemap declarations
python3 scripts/audit_export_seo.py --url https://example.com/ --format markdown --check-robots

# Audit a saved local HTML file (useful if Cloudflare blocks direct fetch)
python3 scripts/audit_export_seo.py --file ./product-page.html --format json
```

Outputs a **0–100 B2B Export SEO Readiness Score** and prioritized **P0 / P1 / P2** remediation actions.

---

## License

MIT License — see [LICENSE](LICENSE).
