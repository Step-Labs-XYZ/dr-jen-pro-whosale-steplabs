# Phase 6 claim-removal handoff — Dr. Jen Dental Pro

**Scope:** staged theme settings plus proposed Admin and print/QR changes. This is
not authorization to save Admin changes, publish the theme, withdraw files, or
submit artwork to print. Confirm formula records and approvals first.

## Unpublished QA routing — Gel and Perio

The normal Perio and Dry Mouth Gel URLs share `product.c-new-template.json`.
This follow-up restores that template to the exact Pro Main bytes, so both
normal URLs are intended to remain Main-like. After independent review and the
separate unpublished overlay, use
`/products/dr-jens-nano-hydroxyapatite-mouth-gel?view=c-phase6-gel-preview`
in the verified Pro preview session for theme `195584262420` to QA the approved
Gel deltas. The alternate template copies the approved Gel JSON byte-for-byte.
The view parameter selects rendering for that request; it neither reassigns
the product nor limits use of the view to Gel. The ordinary Gel URL, or any
navigation that drops `view`, does not exercise those deltas.

This is a local QA candidate, not release-ready. The only authorized follow-up
overlay files, after independent review, are:

- `templates/product.c-new-template.json`
- `templates/product.c-phase6-gel-preview.json`

Do not upload handoff or test files. No Admin assignment, Admin copy or
metadata, artwork, print/QR or offer changes are part of this correction.
After overlay and readback, verify actual template rendering for Perio, normal
Gel, alternate Gel and scoped controls at 375 px and then 1440 px.

## Shopify Admin — proposed reversible edits

Read-only Shopify Admin GraphQL evidence was collected on 2026-11-25 with
`sl-dev exec drjen-pro`. The selected store was verified as
`dr-jen-wholesale.myshopify.com` (Dr. Jen-Dental Pro), primary domain
`drjenoralcare.com`; this is the Pro store, not Natural. The product rows below
are selected by exact handle and confirmed `templateSuffix` against the six
assigned product templates. No customer, order, credential or mutation fields
were queried. **Nothing was written.**

These are exact proposed values, not authorization to save them. Before an
operator applies any row, export the current Admin value again and compare it
byte-for-byte with the Before value below. If it differs, stop and revise the
proposal; preserve that live value as the rollback value. To reverse an applied
edit, restore the exact saved Before value. The theme's search/social output
mapping is documented after the field plan.

### Product metafields

The metafield Before strings in this subsection are from the earlier audit,
not from the 2026-11-25 GraphQL selection (which intentionally queried only
identity, title, short name, description, SEO and variants). Treat them as
proposals pending a fresh exact-value comparison; if a live value differs or
is absent, stop rather than create/overwrite a metafield.

| Product | Namespace/key | Before (audit finding) | Proposed After |
|---|---|---|---|
| Eggshell | `custom.tag_one` | `First & Only Naturally Derived 10% nHAp` | `Contains Nano-Hydroxyapatite` |
| Fluoride-Free | `custom.tag_two` | `Fluoride-Free` | Keep `Fluoride-Free` |
| Super Paste (both variants/products in scope) | `custom.tag_one` | `Optimal 10% nHAp` | `Contains Nano-Hydroxyapatite` |
| Eggshell, Fluoride-Free, gel | `custom.list` | `10% premium Nanohydroxyapatite` | `Contains Nano-Hydroxyapatite` |
| Super Paste (both products) | `custom.list` | `Fluoride + 10% premium nHAp + Xylitol` | `Fluoride + Nano-Hydroxyapatite + Xylitol` |
| Super Paste Ortho | `custom.list` | `Fluoride + 10% premium nHAp` | Remove this entry until its ingredient list substantiates it; retain the original for rollback |

The audit found Eggshell’s `custom.tag_one` is also used by product filters and
badges, and Super Paste’s `custom.tag_one` is shared by the filters/badges.
These are Admin-backed values: do not hard-code replacements in Liquid. Keep
unrelated badges unchanged. The audit did not identify a Fluoride-Free
`custom.tag_one` value; do not create or alter that field without a fresh Admin
read and AM confirmation.

### Exact Admin field plan — proposed only; no writes performed

Shopify product and variant GIDs, template suffixes, and variant titles/SKUs
below are the live read-only identity evidence. These are the products linked
to the assigned templates; the two Super Paste handles share
`product.c-super-paste-2.json`.

| Template / product | Product ID and handle | Variant ID — title — SKU |
|---|---|---|
| Eggshell | `gid://shopify/Product/9670973980948` — `new-dr-jens-eggshell-10-nano-hydroxyapatite-toothpaste-12-24-pack` | `gid://shopify/ProductVariant/49805473448212` — Cool Mint / Full Case (24 pack) — `WHOLESALE-EGGSHELL-TOOTHPASTE-24`; `gid://shopify/ProductVariant/49805473480980` — Cool Mint / Half Case (12 pack) — `WHOLESALE-EGGSHELL-TOOTHPASTE-12`; `gid://shopify/ProductVariant/52585151529236` — Orange Mango / Full Case (24 pack) — `WHOLESALE-EGG-ORANGE-MANGO-24`; `gid://shopify/ProductVariant/52585151562004` — Orange Mango / Half Case (12 pack) — `WHOLESALE-EGG-ORANGE-MANGO-12` |
| Fluoride-Free | `gid://shopify/Product/8230181667092` — `dr-jens-cool-mint-fluoride-free-toothpaste-with-10-nano-hydroxyapatite-12-24-pack` | `gid://shopify/ProductVariant/47538359959828` — Cool Mint / Half Case (12 pack) — `WHOLESALE-FLUORIDE-FREE-TOOTHPASTE-HALF-CASE`; `gid://shopify/ProductVariant/47538359927060` — Cool Mint / Full Case (24 pack) — `WHOLESALE-FLUORIDE-FREE-TOOTHPASTE`; `gid://shopify/ProductVariant/52492315033876` — Strawberry / Half Case (12 pack) — `WHOLESALE-STRAWBERRY-TOOTHPASTE-HALF-CASE`; `gid://shopify/ProductVariant/52492315066644` — Strawberry / Full Case (24 pack) — `WHOLESALE-STRAWBERRY-TOOTHPASTE`; `gid://shopify/ProductVariant/52525627343124` — Watermelon / Half Case (12 pack) — `WHOLESALE-WATERMELON-12`; `gid://shopify/ProductVariant/52525627375892` — Watermelon / Full Case (24 pack) — `WHOLESALE-WATERMELON-24` |
| Super Paste, Cool Mint | `gid://shopify/Product/8230181830932` — `wholesale-24-pack-super-paste-with-10-nano-hydroxyapatite-fluoride-toothpaste` | `gid://shopify/ProductVariant/47538004164884` — Full Case (24 pack) — `WHOLESALE-SUPER-PASTE`; `gid://shopify/ProductVariant/47538004197652` — Half Case (12 pack) — `WHOLESALE-SUPER-PASTE-HALF-CASE` |
| Super Paste, Strawberry | `gid://shopify/Product/9504292733204` — `dr-jens-strawberry-super-paste-with-fluoride-10-nano-hydroxyapatite-12-24-pack` | `gid://shopify/ProductVariant/49200164405524` — Full Case (24 pack) — `WHOLESALE-STRAWBERRYSUPER-PASTE`; `gid://shopify/ProductVariant/49200164438292` — Half Case (12 pack) — `WHOLESALE-STRAWBERRYSUPER-PASTE-HALF-CASE` |
| Super Paste Ortho | `gid://shopify/Product/10177797161236` — `new-dr-jens-super-paste-ortho-12-24-pack` | `gid://shopify/ProductVariant/52335839117588` — Cool Mint / Half Case (12 pack) — `WHOLESALE-ORTHO-SUPER-PASTE-HALF-CASE`; `gid://shopify/ProductVariant/52335839084820` — Cool Mint / Full Case (24 pack) — `WHOLESALE-ORTHO-SUPER-PASTE` |
| Dry Mouth Gel | `gid://shopify/Product/9627119452436` — `dr-jens-nano-hydroxyapatite-mouth-gel` | `gid://shopify/ProductVariant/49869911982356` — Full Case (36 pack) — `WHOLESALE-MOUTH-GEL`; `gid://shopify/ProductVariant/49869912015124` — Half Case (18 pack) — `WHOLESALE-MOUTH-GEL-HALF-CASE` |

For each product, apply only the product-level edits in the following table.
The “After” title and short name are literal proposed strings:

| Product ID | Field | Exact Before (read 2026-11-25) | Exact proposed After |
|---|---|---|---|
| `9670973980948` Eggshell | `product.title` | `NEW Dr. Jen's Eggshell 10% Premium Nano Hydroxyapatite Toothpaste - 12/24 pack` | `NEW Dr. Jen's Eggshell Nano Hydroxyapatite Toothpaste - 12/24 pack` |
| `9670973980948` Eggshell | `custom.short_name` | `Fluoride-Free Eggshell nHAp` | No change |
| `8230181667092` Fluoride-Free | `product.title` | `Dr. Jen's Fluoride-Free Toothpaste with 10% Premium Nano-Hydroxyapatite - 12/24 Pack` | `Dr. Jen's Fluoride-Free Toothpaste with Nano-Hydroxyapatite - 12/24 Pack` |
| `8230181667092` Fluoride-Free | `custom.short_name` | `Premium Fluoride-Free Toothpaste` | `Fluoride-Free Toothpaste` |
| `8230181830932` Super Paste, Cool Mint | `product.title` | `Dr. Jen's Super Paste™ with Fluoride + 10% Premium Nano-Hydroxyapatite - 12/24 Pack` | `Dr. Jen's Super Paste™ with Fluoride + Nano-Hydroxyapatite - 12/24 Pack` |
| `8230181830932` Super Paste, Cool Mint | `custom.short_name` | `Super Paste™ - Triple Protection, Cool Mint` | `Super Paste™, Cool Mint` |
| `9504292733204` Super Paste, Strawberry | `product.title` | `Dr. Jen's Strawberry Super Paste™ with Fluoride + 10% Premium Nano-Hydroxyapatite - 12/24 Pack` | `Dr. Jen's Strawberry Super Paste™ with Fluoride + Nano-Hydroxyapatite - 12/24 Pack` |
| `9504292733204` Super Paste, Strawberry | `custom.short_name` | `Super Paste™ - Triple Protection, Strawberry` | `Super Paste™, Strawberry` |
| `10177797161236` Super Paste Ortho | `product.title` | `Super Paste Ortho™ with Fluoride + 10% Premium Nanohydroxyapatite — 12/24 Pack` | `Super Paste Ortho™ with Fluoride + Nanohydroxyapatite — 12/24 Pack` |
| `10177797161236` Super Paste Ortho | `custom.short_name` | `Super Paste Ortho™ Toothpaste` | No change |
| `9627119452436` Dry Mouth Gel | `product.title` | `Dr Jen's Dry Mouth Gel with nano Hydroxyapatite - 18/36 pack` | No change |
| `9627119452436` Dry Mouth Gel | `custom.short_name` | `Dry Mouth Gel` | No change |

For `product.descriptionHtml`, the exact live values and proposed replacement
are recorded below. All current descriptions contain claim-bearing, numeric,
or otherwise unverified text; the safe proposal is an empty description, not
invented formula or treatment copy. Shopify may consequently omit a generated
description until approved copy is supplied. In the Before values, `\n` means
one literal U+000A line feed in the stored field, and `\u00a0` means one
U+00A0 non-breaking space. These are escaped field characters, not HTML markup
and not Markdown line breaks.

| Product ID / handle | Exact Before `product.descriptionHtml` | Exact proposed After |
|---|---|---|
| `9670973980948` / Eggshell | `<p>The first and only naturally derived nano-hydroxyapatite, designed to deliver superior performance compared to synthetic nano-hydroxyapatite</p>` | Empty string |
| `8230181667092` / Fluoride-Free | `<p class="product-descrition__text">Dentist-developed Dr. Jen Toothpaste with 10% Nano-Hydroxyapatite provides the ultimate<strong> fluoride-free </strong>and<span data-mce-fragment="1"> using proven ingredients that helps protect tooth enamel</span>. <strong data-mce-fragment="1"> 12 or 24 Pack</strong></p>` | Empty string |
| `8230181830932` / Super Paste, Cool Mint | `<p>Dr. Jen Super Paste combines super ingredients 10% Nano-Hydroxyapatite and Fluoride which<span data-mce-fragment="1">\u00a0is <a href="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5390120/">clinically</a> proven\u00a0to outperform fluoride\u00a0alone toothpaste.</span></p>\n<p><span>Using triple protection remineralizing ingredients, <meta charset="utf-8">10% Nano-Hydroxyapatite, Fluoride &amp; Xylitol that helps to keeps enamel strong.</span></p>` | Empty string |
| `9504292733204` / Super Paste, Strawberry | `<p>Dr. Jen Super Paste combines super ingredients 10% Nano-Hydroxyapatite and Fluoride which<span data-mce-fragment="1">\u00a0is <a href="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5390120/">clinically</a> proven\u00a0to outperform fluoride\u00a0alone toothpaste.</span></p>\n<p><span>Using triple protection remineralizing ingredients, <meta charset="utf-8">10% Nano-Hydroxyapatite, Fluoride &amp; Xylitol that helps to keeps enamel strong.<br></span></p>` | Empty string |
| `10177797161236` / Super Paste Ortho | `<p><meta charset="utf-8"><span></span><span></span><span>Break through toothpaste for patients in braces or aligners! Super Paste Ortho is designer to offer triple protection using fluoride nanohydroxyapitite + xylitol which helps to prevent demineralization during orthodontic treatment reducing white spot lesions, supports improved gingival health during treatment and reduce braces and aligner breath.</span></p>` | Empty string |
| `9627119452436` / Dry Mouth Gel | `<p class="p1"><span style="font-family: -apple-system, BlinkMacSystemFont, 'San Francisco', 'Segoe UI', Roboto, 'Helvetica Neue', sans-serif; font-size: 0.875rem;">Give your patients suffering from xerostomia advanced protection and moisturizing with Dr. Jen’s breakthrough Dry Mouth Gel with nano Hydroxyapatite, formulated with nano-Hydroxyapatite and xylitol. This innovative gel not only relieves discomfort associated with dry mouth but also offers long-lasting protection to strengthen enamel and support gum health.</span></p>\n<p class="p1"><strong>21/42 Packs Available</strong></p>\n<p class="p1"><span class="Apple-tab-span"> </span>•<span class="Apple-tab-span"> </span><b>Fluoride-Free</b><b></b></p>\n<p class="p1"><span class="Apple-tab-span"> </span>•<span class="Apple-tab-span"> </span><b>No Sodium Lauryl Sulfate</b></p>\n<p class="p1"><b></b>•<span class="Apple-tab-span"> </span><b>No Artificial Colors<br><br><br></b><strong>Ingredients:</strong><b><span> </span></b>Glycerin, water, xylitol, nano-hydroxyapatite, sodium gluconate, cellulose gum,\u00a0citrus grandis (grapefruit) seed extract, natural flavor, vitamin K2, vitamin D3.</p>` | Empty string |

#### SEO and social-sharing mapping / exact plan

Fresh read-only query `ScopedProductSeoRefresh` returned one Eggshell record
with both SEO fields populated and five other scoped records with both fields
null. This agrees with the independent review reads; there is no conflicting
Shopify response. The prior handoff's “all six null” statement was a
documentation/transcription error and is corrected here.

| Product ID | Field | Exact Before (fresh read 2026-11-25) | Exact proposed After |
|---|---|---|---|
| `9670973980948` Eggshell | `seo.title` | `Dr. Jen's Eggshell 10% Nano Hydroxyapatite Toothpaste - 12/24 pack` | `NEW Dr. Jen's Eggshell Nano Hydroxyapatite Toothpaste - 12/24 pack` |
| `9670973980948` Eggshell | `seo.description` | `NEW Dentist-developed Dr. Jen's Premium 10% nano Hydroxyapatite toothpaste derived from Eggshell delivers higher levels of remineralizing providing the ultimate fluoride-free proven ingredient toothpaste using natural clinically proven ingredients.` | `Eggshell toothpaste.` |
| Other five scoped products | `seo.title`, `seo.description` | Both are null/unset for each product. | No change; leave unset. |

The Eggshell SEO title After intentionally matches the proposed revised
`product.title`; the description After uses only the verified product identity
and removes the claim-bearing override. Save the exact Before strings for
rollback. Re-read before any edit and stop if either value differs. No Admin
write is authorized by this handoff.

- **Read-history distinction:** the earlier `ScopedProducts` GraphQL response
  in the prior implementation session already contained non-null Eggshell SEO
  values. The later handoff incorrectly summarized them as null. This
  follow-up's fresh `ScopedProductSeoRefresh` returned those same two strings
  and null/null for the other five; reviewer #2545 independently confirmed the
  same Eggshell values twice. The discrepancy is in the previous handoff text,
  not between Shopify reads.

- For the five products whose SEO overrides are null, keep them unset; Shopify
  falls back to product title/description. For Eggshell, do not leave the
  non-null override untouched: apply the explicit proposed values above only
  after the live Before strings match and an owner approves.
- This theme has no separate product social-copy metafield in the checked
  rendering path. `snippets/social-meta-tags.liquid` derives product
  `og:title` and `twitter:title` from `product.title`; Twitter description from
  `product.description`; and Open Graph description from Shopify's
  `page_description`. `layout/theme.liquid` also uses `page_description` for
  the standard description tag. Proposed action: do not create or edit a
  guessed social field. The title changes above flow through the title tags;
  clearing descriptions may produce blank/omitted description tags depending
  on Shopify's `page_description` fallback. This runtime fallback was not
  rendered or independently verified.
- **BLOCKED — exact rendered social/SEO output:** the theme/platform computes
  description tags from Admin values. The exact field-level proposal is above,
  but the resulting rendered tags have not been checked. The owner must approve
  the replacement copy and an authorized rendered check before treating
  social/SEO output as final. Do not invent additional namespace/key fields or
  assert rendered output without that check.

- Verify formula records before retaining any numeric, source, derivation,
  efficacy or ingredient-list assertion in Admin copy/metafields. Ortho's
  staged ingredient modal says `Sodium Fluoride` only; do not restore `0.22%`
  without its formula record.
- Preserve the Fluoride-Free tag `Fluoride-Free`; this handoff does not ask to
  remove the product’s fluoride-free identity.

## Print, QR and Shopify Files

- **1-pack brochures:** redline artwork claims including “10%,”
  double/triple protection, outperforming fluoride, prescription/Rx
  replacement, and unsupported caries/sensitivity claims. Keep branding and
  layout. Request editable source masters; do not fabricate replacement masters.
- **2-coupon pads:** redline optimal-concentration and efficacy claims, Rx
  replacement, and unsupported halitosis/sensitivity claims. Keep the existing
  offer only after owner verification.
- **QR/offer:** QR currently resolves to `https://drjennatural.com/` and the
  panel states `20% first purchase` with code `20OFF!`. No expiry or offer terms
  were verified. Remove the panel if the owner cannot verify the offer, or use
  an owner-authorized offer landing page if verified. No redemption or
  destination changes are made here.
- **Shopify Files:** `drjen-booklet-FINAL-1223.pdf` is outdated and no live link
  was found in the audit. Inventory references before withdrawal. Do not delete
  the PDF or redesign the booklet in this phase.
- Samples, patient handouts and alternate Eggshell/Fluoride-Free brochures
  require their original source files and owner review. No print assets were
  edited or submitted.

## Theme artwork inventory and verification limits

- Inspected the local desktop and mobile `assets/nhap-compare--desktop.png` and
  `assets/nhap-compare--mobile.png`. Both visibly state `10% nHAp`, assert a
  “proven necessary clinical amount,” and compare Dr. Jen against other
  toothpaste brands. Their code reference is the legacy
  `sections/nHap-compare.liquid`; neither filename is referenced by the scoped
  Shop All/PDP templates. They remain unchanged because they belong to a
  separate legacy page, not the assigned active PDPs.
- The local `assets/nhap--before.jpg` and `assets/nhap--after.jpg` microscopy
  images have no embedded copy. `assets/nhap-history.png` is a product/lifestyle
  image whose tube visibly carries a `100% Nano-Hydroxyapatite` seal and
  efficacy claims. CodeGraph confirms it is rendered by
  `sections/nHap-history.liquid` in `templates/page.landing--science.liquid`,
  which also includes the legacy nHAp comparison sections. This landing page
  is not one of the six assigned Shop All/PDP templates, so it was not changed.
  **BLOCKED for any claim that Phase 6 removed all old site artwork:** the owner
  must confirm whether this separate legacy landing page is in scope and
  provide formula/evidence support or authorize a separate redline. Do not
  delete its assets or alter the page without that scope decision.
- Active scoped PDPs referenced remote Shopify Files artwork for the study
  chart, nHAp grade comparison, Fluoride-Free before/after and Ortho
  comparison. Those remote images were not readable from this checkout and no
  Shopify Files read/write was authorized. Their claim-bearing sections are
  disabled in the staged templates and the corresponding image settings are
  cleared in the approved Phase 6 settings. For Gel those settings now apply
  only to the alternate QA view; normal Gel retains Main settings.
- At the original handoff no local Forge preview or authorized non-production
  theme server was available. An unpublished Pro preview was later overlaid and sampled in
  runtime QA (#962–#963). Shop All remains unverifiable without authorized Pro
  access; the Ortho ingredient modal failed on both themes at both widths.
  Runtime QA did not establish a clean console, complete axe coverage, or
  removal of catalog, Science, artwork or print claims. This follow-up has
  not yet been uploaded or retested on that preview.
- The stock Harness `qa-static` sensor passed on all six assigned JSON
  templates: JSON validity passed and Theme Check reported 0 errors/0 warnings
  on those paths. The Liquid section-check is not applicable because this
  follow-up changes no Liquid sections/snippets. Full `shopify theme check
  --output json` exits 1 on both base and final branch with 308 errors/847
  warnings across 268 files; normalized full-report comparison found 0 new,
  0 removed diagnostics, with 0 diagnostics on the six changed template paths.

The orange-mango product returns 404 and was not changed. Perio study and MIxt
materials belong to other phases and were not changed. This implementation
performed only the scoped read-only Admin GraphQL queries described above; it
made no Admin, Shopify Files, product, order, ClickUp, print, or live theme
writes. The theme’s active configured `badge_right_2` text
`ONLY NATURALLY DERIVED TOOTHPASTE` was blanked only in the scoped Eggshell and
Fluoride-Free templates; the audit says that value is not rendered, so confirm
Admin output before considering it a visible-content change. No Natural store
template was touched.
