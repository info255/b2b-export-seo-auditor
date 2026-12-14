# Multilingual & Hreflang SEO for B2B Export Sites

Use this reference when auditing or setting up multi-language export websites (English + Spanish, German, French, Japanese, Korean, Arabic, Russian, etc.) on WordPress (TranslatePress, WPML, Polylang) or Shopify Markets.

## 1. URL Structure Best Practice

- **Recommended: Subdirectories** (`example.com/es/`, `example.com/de/`, `example.com/ja/`).
  - Consolidates domain authority onto one root domain.
  - Simplifies SSL, CDN, and Google Search Console property management.
- **Avoid query-parameter languages** (`example.com/?lang=es`) — poor crawl clarity and messy analytics.
- **Avoid auto-IP redirects** — never force-redirect Googlebot (which usually crawls from US IPs) away from `/es/` or `/de/` pages. Use a visible language switcher instead.

## 2. Hreflang Validation Rules

Every multilingual page must follow 4 strict rules:
1. **Self-referencing**: The `/es/` page must include an `hreflang="es"` link pointing to itself, in addition to links to `en`, `de`, etc.
2. **Reciprocal (bidirectional)**: If `en` points to `es`, then `es` must point back to `en`. One-way hreflang links are ignored by Google.
3. **`x-default` fallback**: Always include `<link rel="alternate" hreflang="x-default" href="https://example.com/..." />` pointing to your primary international version (usually English).
4. **Canonical alignment**: Never point a translated page's `<link rel="canonical">` back to the English URL — each language URL must be **self-canonical**, and every URL listed in `hreflang` must return HTTP `200` and be indexable (no `noindex` URLs in `hreflang` clusters).

### Valid Example
```html
<link rel="canonical" href="https://example.com/es/cnc-machining/" />
<link rel="alternate" hreflang="en" href="https://example.com/cnc-machining/" />
<link rel="alternate" hreflang="es" href="https://example.com/es/cnc-machining/" />
<link rel="alternate" hreflang="de" href="https://example.com/de/cnc-machining/" />
<link rel="alternate" hreflang="x-default" href="https://example.com/cnc-machining/" />
```

## 3. Preventing Machine-Translation Index Bloat (Core Update Safeguard)

One of the most common causes of B2B export traffic crashes is enabling 10–20 auto-translated languages across 100+ blog posts without human review:
- **Prioritize money pages first**: Translate and human-review Homepage, Top Categories, Top Products, OEM/ODM, About, and Contact pages for your **top 2–4 target export markets**.
- **Check SEO metadata per language**: Ensure `<title>`, `<meta name="description">`, `alt` attributes, and navigation labels are actually translated (not left in English or garbled literal translations of technical terms like *"die casting"*, *"injection molding"*, *"MOQ"*).
- **Guard against `noindex` + `hreflang` conflicts**: If you `noindex` a low-value blog post in English, also remove or `noindex` its translated clones and strip them from `hreflang` and XML sitemaps.
- **Keep `<html lang="...">` accurate**: Make sure `/es/` renders `<html lang="es">` (not `<html lang="en-US">`).
