# B2B Manufacturer JSON-LD Schema Templates

Use these clean, Google-compliant JSON-LD templates for B2B export websites. Replace all `[PLACEHOLDER]` fields with verified business facts — **never fabricate star ratings, review counts, or fake `$0.00` prices**.

## 1. Organization Schema (Homepage / Global)

```json
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "[Company Legal or Brand Name]",
  "url": "https://[yourdomain.com]/",
  "logo": "https://[yourdomain.com]/wp-content/uploads/logo.png",
  "description": "[Concise 1-sentence factual description of what you manufacture and export]",
  "contactPoint": {
    "@type": "ContactPoint",
    "contactType": "sales",
    "email": "sales@[yourdomain.com]",
    "telephone": "+[CountryCode]-[Number]",
    "availableLanguage": ["English"]
  },
  "sameAs": [
    "https://www.linkedin.com/company/[your-company]/",
    "https://www.youtube.com/@[your-channel]"
  ]
}
</script>
```

## 2. Quote-Based B2B Product Schema (No Fake E-Commerce Prices)

Many B2B WordPress/WooCommerce sites trigger Google Search Console errors because they output e-commerce `Offer` blocks with `price: 0`. For custom/quote-based B2B products, omit fake prices or use `priceSpecification` only when you publish a real unit price range, and include concrete technical `additionalProperty` specs:

```json
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "[Product Name & Model]",
  "sku": "[SKU-001]",
  "image": [
    "https://[yourdomain.com]/images/[product-main].webp"
  ],
  "description": "[Factual summary of material, dimensions, industrial application, and customization]",
  "brand": {
    "@type": "Brand",
    "name": "[Brand Name]"
  },
  "manufacturer": {
    "@type": "Organization",
    "name": "[Company Name]"
  },
  "material": "[e.g., 6061-T6 Aluminum Alloy]",
  "additionalProperty": [
    {
      "@type": "PropertyValue",
      "name": "MOQ",
      "value": "[e.g., 200 pcs]"
    },
    {
      "@type": "PropertyValue",
      "name": "Lead Time",
      "value": "[e.g., 15-20 business days]"
    },
    {
      "@type": "PropertyValue",
      "name": "Customization",
      "value": "OEM / ODM (Logo, Dimensions, Packaging)"
    }
  ]
}
</script>
```

## 3. BreadcrumbList Schema (Category & Product Pages)

```json
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Home",
      "item": "https://[yourdomain.com]/"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "[Category Name]",
      "item": "https://[yourdomain.com]/[category-slug]/"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "[Product Name]",
      "item": "https://[yourdomain.com]/[category-slug]/[product-slug]/"
    }
  ]
}
</script>
```

## 4. FAQPage Schema (Product, Category & Buying Guides)

Only mark up Q&As that are **visibly displayed** on the page:

```json
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is the minimum order quantity (MOQ) for [Product Name]?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "[Exact verified MOQ policy, including sample availability.]"
      }
    },
    {
      "@type": "Question",
      "name": "Do you support custom OEM/ODM dimensions and private labeling?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "[Exact verified customization options and tooling/sample lead time.]"
      }
    }
  ]
}
</script>
```
