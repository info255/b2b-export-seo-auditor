# B2B Export Keyword Taxonomy & Page-Ownership Mapping

Use this reference when mapping keywords to URLs, fixing keyword cannibalization, or designing SEO architecture for a B2B export website.

## 1. B2B Buyer-Intent Modifiers (vs. B2C Retail Noise)

Avoid competing head-to-head against Amazon, Home Depot, or B2C retailers on bare consumer terms (e.g., `"water bottle"`). Anchor money pages around **commercial B2B modifiers**:

| Intent Layer | High-Value B2B Modifiers | Target Page Type |
| :--- | :--- | :--- |
| **Manufacturing / Factory** | `manufacturer`, `factory`, `OEM`, `ODM`, `custom`, `contract manufacturing`, `private label` | Homepage, OEM/Custom Page |
| **Wholesale / Distribution** | `wholesale`, `bulk`, `supplier`, `exporter`, `distributor`, `B2B`, `factory direct` | Category / Collection Pages |
| **Technical / Specification** | `[material]`, `[grade]`, `[IP rating]`, `[standard/ASTM/DIN/ISO]`, `[dimension/capacity]` | Product Detail Pages |
| **Application / Industry** | `for automotive`, `for medical`, `for hospitality`, `for food processing`, `industrial` | Solution / Application Pages |
| **Procurement Research** | `how to choose`, `vs`, `cost breakdown`, `MOQ`, `tolerance guide`, `compliance checklist` | Blog / Buying Guides |

## 2. One-Cluster-to-One-URL Ownership Matrix

Keyword cannibalization happens when a homepage, a category page, and 3 blog posts all target the exact same head term. Assign strict ownership:

```text
Homepage           -> Brand + Core Factory Positioning (1–2 broad terms)
├── /products/     -> Broad Catalog Hub
│   ├── /category-a/            -> Broad Plural Commercial Term ("custom silicone gaskets")
│   │   ├── /category-a/sku-1/  -> Specific Spec / Material Term ("FDA food-grade silicone O-ring")
│   │   └── /category-a/sku-2/  -> Specific Spec / Material Term ("high-temp fluorosilicone gasket")
├── /oem-odm/      -> Custom Manufacturing & Engineering Capability
├── /applications/ -> Industry Use-Cases (Medical, Automotive, Solar, etc.)
└── /blog/         -> Informational & Comparison Guides (link UP to Category & Product pages)
```

### Anti-Cannibalization Rules
1. Never write a blog post whose title targets the exact same commercial keyword as an existing Category page (e.g., if `/custom-metal-stamping/` exists, the blog should target `"progressive die vs transfer die metal stamping"` and link up to `/custom-metal-stamping/`).
2. Avoid creating dozens of near-identical thin product pages that only differ by color or minor size — consolidate variants into a single rich spec-table page unless each variant has distinct search demand.
3. Keep URL slugs short, lowercase, hyphen-separated, and English-clean (`/products/cnc-aluminum-enclosure/` — never `/product-12345/` or `/产品-铝外壳/`).

## 3. Title Tag & Meta Description Formulas

- **Category Page Title (50–60 chars)**:
  `Custom [Product] Manufacturer & Wholesale Supplier | [Brand]`
- **Product Page Title (50–60 chars)**:
  `[Key Spec] [Product Name] — OEM/ODM Factory | [Brand]`
- **Meta Description (130–155 chars)**:
  `Direct factory [Product] with [verified spec/material]. OEM/ODM customization, [MOQ] MOQ, fast sampling & global shipping. Request a quote.`
