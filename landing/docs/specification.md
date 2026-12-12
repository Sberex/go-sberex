# Sberex / DeFiMon — One-page landing website
## Technical and content implementation specification

**Version:** 1.0 · 12 December 2026  
**Public website:** https://www.sberex.com/  
**Application:** https://app.sberex.com/  
**X:** https://x.com/sberex  
**GitHub:** https://github.com/Sberex/DeFiMon  
**Design direction:** Institutional Finance, consistent with DeFiMon Institutional View  
**Status:** Proposed implementation requirements; no code or deployment changes made.

## 1. Purpose and scope

Create a fast, polished, English-language, single-page public website introducing Sberex and its flagship product DeFiMon. Its primary purpose is to communicate the product's value and direct interested visitors into the existing application at `https://app.sberex.com/`.

Brand architecture:

- **Sberex** is the project/umbrella brand, hosted on `www.sberex.com`.
- **DeFiMon** is the flagship DeFi portfolio analytics and monitoring application, hosted on `app.sberex.com`.
- **Primary tagline:** “Clarity in a complex DeFi world.”
- **Brand descriptor:** “Decentralized Finance Intelligence.”

Audience: active DeFi users, lending and liquidity providers, portfolio managers, researchers and institutional teams evaluating on-chain positions. Aim for credible financial technology rather than speculative crypto marketing.

Primary conversion: click **Launch DeFiMon** / **Launch App**. Secondary conversions: visit GitHub or follow `@sberex` on X. The landing site is informational; it does not need login, wallet connection, wallet lookup, RPC calls, financial APIs, a database, a CMS or a backend. No pricing plans, testimonials, client logos, TVL/user metrics or security audit claims unless separately verified and approved. No contact form or tracking by default.

MUST means required for initial release; SHOULD means recommended unless a concrete implementation constraint is documented. Preserve the existing application and its DNS, routes, APIs, monitoring, transaction safeguards and deployment workflow.

## 2. Page architecture

Use a single document, with semantic landmarks and anchor navigation. Sections in order:

| Order | Section / ID | Purpose | Layout on desktop |
|---|---|---|---|
| 1 | Header | Brand, navigation, X, main CTA | Single horizontal row |
| 2 | Hero / `#home` | Value proposition and product preview | 46:54 text / preview split |
| 3 | Capabilities strip | Quick context without unsupported statistics | Three compact items |
| 4 | Features / `#product` | Six core DeFiMon features | 3 × 2 grid |
| 5 | Coverage / `#coverage` | Supported networks and protocols | Network grid + protocol wordmarks |
| 6 | Principles | Non-custodial analytics, transparent methods, data quality | Three columns |
| 7 | About / `#about` | Sberex mission and DeFiMon positioning | Compact two-column or text block |
| 8 | Community / `#community` | X account and GitHub | Compact horizontal panel |
| 9 | Final CTA | Convert interested visitors | Navy full-width band |
| 10 | Footer | Official links, disclosures, copyright | Two rows |

All sections must remain on the same page. No separate marketing subpages are required. Do not repeat large identical headings, overuse gradient effects, or add an animated carousel. Keep the desktop page compact enough to scan, with a clear hero and CTA above the fold at 1440 × 900 and an obvious CTA at 390 × 844.

## 3. Exact English content and UI behavior

### 3.1 Header

Left: `sberex.` wordmark; accessible link to `#home` with name “Sberex home”. Prefer an existing approved logo if available; otherwise use a text wordmark with a blue full stop.

Desktop navigation: **Product** → `#product`, **Coverage** → `#coverage`, **About** → `#about`. X logo → `https://x.com/sberex`, accessible label “Sberex on X”. Primary button **Launch App** → `https://app.sberex.com/`.

Header height 72 px desktop / 64 px mobile, white background, bottom border. Sticky at top with appropriate z-index. Mobile: wordmark + Launch App + accessible menu toggle for anchor links and social account. Close menu on Escape, selection or outside interaction; keep keyboard focus usable. Do not use a clickable icon without an accessible label.

### 3.2 Hero

Eyebrow: **DECENTRALIZED FINANCE INTELLIGENCE**

H1: **Clarity in a complex DeFi world.**

Supporting line: **Understand your portfolio. Monitor your risks. Discover better opportunities.**

Body: “Sberex develops tools for decentralized finance analytics and financial intelligence. Our flagship product, DeFiMon, helps you understand your assets, liabilities, estimated profitability and risk across blockchain networks and DeFi protocols.”

Primary CTA: **Launch DeFiMon** → `https://app.sberex.com/`.
Secondary CTA: **View on GitHub** → `https://github.com/Sberex/DeFiMon`.

Microcopy beneath CTAs: “Portfolio analysis by public wallet address. No wallet connection required.”

Right-hand visual: a static, locally rendered preview of the Institutional View dashboard, preferably an approved and sanitized screenshot of the actual implemented dashboard. Until such a screenshot is available, construct an HTML/CSS or SVG illustration using the following coherent example:

| Metric | Illustrative display |
|---|---|
| Net portfolio value | $500,000 |
| Estimated monthly net income | +$4,200 |
| Portfolio APR | 10.08% |
| Minimum health factor | 1.08 · High risk |
| Network exposure (positive illustrative net values) | Ethereum 42%, Plasma 28%, Arbitrum 30% |

Use a four-KPI arrangement with the navy net-value tile, two green income/return numbers, and amber risk indication. The APR illustration equals $4,200 × 12 / $500,000. Show the caption “Illustrative portfolio data” visibly within or directly under the preview. Do not show a real wallet address, an unverified live data badge, invented historical returns, or live user data. A decorative mockup must not contain fake working controls. Do not imply portfolio performance is guaranteed or that 1.08 is a universal risk classification across all protocols. If a real screenshot replaces the example, review it for private identifiers and label its date/example nature appropriately.

### 3.3 Capabilities strip

Use three modest factual labels with icons, not oversized unsupported statistics:

- **Multichain coverage** — Analyze supported networks in one workspace.
- **Lending & liquidity analytics** — Understand positions, rates and debt.
- **Read-only portfolio monitoring** — Analyze public addresses without connecting a wallet.

If the implementation opts to use “8 networks” or a protocol count, derive it from verified release coverage and keep a single source of truth. Do not claim 24/7 alerts, complete coverage or real-time guarantees.

### 3.4 Features (`#product`)

Heading: **Your DeFi portfolio. One clear view.**

Intro: “DeFiMon turns complex on-chain information into structured financial insights, helping users understand their positions and evaluate opportunities.”

Use six feature cards. Cards have icons, a heading and a short paragraph; they are not individually clickable unless a verified destination is available.

| Feature | Public description | Icon concept |
|---|---|---|
| Portfolio Analytics | Monitor wallet balances, supplied assets, outstanding debt, liquidity positions, rewards and checked net portfolio value. | wallet |
| Yield Intelligence | Analyze estimated monthly net income, portfolio APR, borrowing costs, intrinsic asset yields and verified incentives. | chart-no-axes-combined |
| Risk Management | Understand health factors, liquidation boundaries and collateral exposure using protocol-specific risk information. | shield-alert |
| Market Discovery | Explore lending markets, compare supply and borrowing rates, and identify potential alternatives. | search |
| Strategy Research | Explore savings stablecoins, leveraged lending strategies and publicly available DeFi position snapshots. | layers |
| Smart Alerts | Monitor supported changes in market liquidity and utilization through configurable notifications. | bell-ring |

Confirm Strategy Research wording and alert availability against the deployed application before publishing. Remove any capability not yet deployed or label it clearly as planned; do not invent new features for this landing page.

### 3.5 Coverage (`#coverage`)

Heading: **Built for the multichain world.**

Body: “Analyze supported DeFi positions across blockchain networks, lending markets, vaults and liquidity protocols.”

Networks, as documented in the previously reviewed application (verify against the release branch): Ethereum, Arbitrum, Base, Plasma, BNB Smart Chain, Avalanche, Monad, Arc.

Protocols: Aave, Morpho, Fluid, Compound, Euler, Spark, Pendle, Uniswap, Sky, Ethena, Lista DAO, Curve LlamaLend. Versions and supported products vary. Use verified local logo assets only where permitted; otherwise use text labels. No unverified logo downloads, generated imitations of official logos, or “partners” heading. Integration does not imply commercial partnership, endorsement or certification.

Visible footnote: “Coverage varies by network and protocol. Some holdings, rates and prices may be unavailable or incomplete.”

Use eight network tiles in 4 × 2 desktop or 2 × 4 mobile layout, with protocol names below as a responsive text/wordmark grid. Do not use an auto-scrolling logo marquee. Keep a simple `site-config` or static data module containing these lists, with a review date if maintained.

### 3.6 Principles

Heading: **Your assets. Your control.**

Three items:

- **Non-custodial analytics.** Portfolio monitoring requires only a public wallet address, not a wallet connection or transaction signing.
- **Transparent methodology.** Financial estimates are based on supported on-chain data, verified rates and documented calculation methods.
- **Honest data coverage.** Unavailable and partially checked balances, rates and prices are explicitly identified in the application.

Short disclosure: “DeFiMon may publish qualifying position snapshots and wallet references in accordance with the application's disclosures. Portfolio analytics is read-only; separate transaction features, where available, have their own wallet-connection and signing requirements.”

Do not claim that all app features are read-only, that wallet checks are private or anonymous, that the product guarantees asset security, or that the code is licensed as open source without verifying the relevant license.

### 3.7 About (`#about`)

Heading: **Making decentralized finance more understandable.**

“Sberex is a technology project focused on decentralized finance analytics, risk management and financial intelligence. We believe better-informed financial decisions start with reliable data, transparent calculations and a clear understanding of risk.

DeFiMon is our flagship application, designed to help individual and professional DeFi users navigate a complex multichain ecosystem.”

Avoid statements implying regulated financial advisory services, assets under management, verified enterprise customers, a particular legal entity or a geographic jurisdiction unless approved separately.

### 3.8 Community (`#community`)

Heading: **Stay connected.**

“Follow Sberex for product updates, DeFi research, market insights and new features.”

- **Follow @sberex** with X icon → `https://x.com/sberex`
- **Explore GitHub** with GitHub icon → `https://github.com/Sberex/DeFiMon`

Both must be accessible links and open in a new tab (`target="_blank" rel="noopener noreferrer"`). Use no embedded X feed, GitHub widget, third-party social script or external tracking pixel.

### 3.9 Final CTA

Dark navy section with white heading: **Make better-informed DeFi decisions.**

Supporting line: “Explore your portfolio with DeFiMon.”

Button: **Launch DeFiMon** → `https://app.sberex.com/`. On navy use a white surface with navy label (or an equivalently high-contrast treatment).

### 3.10 Footer

Brand: **sberex.** — Decentralized Finance Intelligence.

Links: DeFiMon → `https://app.sberex.com/`; X / @sberex → `https://x.com/sberex`; GitHub → `https://github.com/Sberex/DeFiMon`.

Copyright: “© 2026 Sberex.” (May use build-time year or a maintained content constant.)

Disclaimer: “Information is provided for analytical and informational purposes only and does not constitute investment advice. Estimates may change, and DeFi activities involve risk.”

Do not create nonfunctional Privacy Policy or Terms links; add approved legal pages or links only if supplied. Ensure material public-snapshot disclosures remain visible, not hidden in a collapsed footer.

## 4. Visual system

Align with the previously specified Institutional View; avoid the legacy olive/lime dashboard palette. Use a white/light-grey background, deep navy typography, blue interactive accents, restrained borders and minimal shadows.

```css
:root {
  color-scheme: light;
  --bg: #F3F6FA;
  --surface: #FFFFFF;
  --surface-alt: #F8FAFC;
  --border: #DCE3ED;
  --text: #142239;
  --muted: #52647B;
  --navy: #142D58;
  --navy-muted: #D5E2F5;
  --primary: #2457D6;
  --primary-hover: #1946B8;
  --primary-soft: #EAF0FF;
  --positive: #087952;
  --negative: #B52F43;
  --warning: #94530A;
  --analytics-accent: #2196A8;
  --radius-card: 16px;
  --radius-button: 10px;
  --container: 1280px;
  --font-body: 'DM Sans Variable', system-ui, sans-serif;
  --font-heading: 'Manrope Variable', var(--font-body);
}
```

| Element | Desktop | Mobile |
|---|---|---|
| Content maximum width | 1280 px | 100% |
| Outer horizontal padding | 40 px | 20 px (16 px on narrow devices) |
| Hero headline | 56–64 px, line-height 1.10 | 36–42 px |
| Section heading | 34–40 px | 28–32 px |
| Body | 16–18 px, line-height 1.6 | 16 px |
| Eyebrow / microcopy | 12–14 px | 12–14 px |
| Primary button | 48–52 px high | 48 px high |
| Feature card padding | 24 px | 20 px |
| Section vertical padding | 72–96 px | 48–56 px |
| Grid gap | 24 px | 16 px |

Use `clamp()` for fluid typography. Self-host existing licensed WOFF2 variable fonts (only necessary subsets/weights) or use system fonts if unavailable. Retain applicable font and icon license notices. Use locally bundled Lucide SVGs or equivalent accessible icons. No external icon/font CDN. Buttons use solid blue on white/light surfaces. Add a visible focus ring. Financial values use tabular numerals. Never rely on color alone for status. No video background, parallax, excessive animation, glassmorphism or decorative crypto coin imagery. Respect `prefers-reduced-motion`.

## 5. Responsive layout and accessibility

- At ≥1024 px: two-column hero, 3-column feature grid, 4-column network grid, horizontal navigation.
- At 768–1023 px: stacked or balanced hero depending on available width, 2-column feature and network grids; collapse navigation as needed.
- At <768 px: single-column hero and feature cards, 2-column network grid, mobile header/menu; CTAs wrap or become full width. Keep preview readable without horizontal scroll.
- At 320 CSS px: no clipping, overlapping text or horizontal document scroll. Preserve readable touch targets (target at least 44 × 44 CSS px).
- Use semantic `header`, `nav`, `main`, `section`, `footer`, one H1, ordered H2/H3, meaningful link names, skip-to-content link and keyboard-visible focus. Decorative SVGs are hidden from assistive technology; meaningful screenshots have concise alt text. A CSS-generated mockup should have an accessible description, avoiding redundant narration.
- Meet WCAG 2.2 AA target, including text contrast, non-text contrast, keyboard access, reflow, accessible menu state and reduced motion. Do not claim compliance without testing.
- Anchor destinations must remain visible beneath the sticky header (`scroll-margin-top`). Smooth scrolling is optional and disabled under reduced motion.

## 6. Official links and interaction contract

| Element | Destination | Behavior |
|---|---|---|
| Header Launch App | `https://app.sberex.com/` | Same tab |
| Hero / final Launch DeFiMon | `https://app.sberex.com/` | Same tab |
| Footer DeFiMon | `https://app.sberex.com/` | Same tab |
| Header X icon | `https://x.com/sberex` | New tab |
| Community Follow @sberex | `https://x.com/sberex` | New tab |
| Footer X | `https://x.com/sberex` | New tab |
| Hero / community / footer GitHub | `https://github.com/Sberex/DeFiMon` | New tab |
| Product / Coverage / About | `#product`, `#coverage`, `#about` | Same document |

Use normal anchor links, not JavaScript redirects. Do not require wallet entry before opening the app. Do not add tracking query parameters or automatically transmit visitor identifiers. Confirm all absolute URLs at release. Use accessible new-tab labels or visual indicators consistently. The application CTAs must work even when JavaScript is disabled.

## 7. Technical architecture

Preferred solution: static HTML and CSS with minimal progressive-enhancement JavaScript for the mobile navigation. If using the existing repository and Vite is convenient, build a separate static entry/target or separately hosted landing project. Do not replace the existing `app.sberex.com` build or its `index.html` without separating deployment targets. Do not introduce React merely for the landing page unless there is an established shared-component build strategy.

Proposed independent structure (adapt to current hosting):

```text
landing/
  index.html
  styles.css
  main.js                    # only mobile-menu enhancement, if needed
  assets/
    favicon.svg
    og-image.png             # 1200 × 630, approved landing artwork
    defimon-preview.webp     # optional; omit if HTML/CSS preview
    fonts/                   # optional self-hosted licensed fonts
    icons/                   # local verified SVGs, if used
  robots.txt
  sitemap.xml
  README.md                  # build/hosting instructions and coverage update process
```

Plain static source should deploy without dependency installation. A Vite implementation must generate a self-contained static output, with all asset paths valid at the domain root. Keep content/config centralized where practical; use normal HTML for SEO and progressive enhancement. Do not call DeFiMon's APIs to load the landing preview, protocol lists, wallet values or other content. No secrets in the HTML, JS or environment exposed to clients. Escape static/generated HTML correctly and avoid unsafe inline HTML from any dynamic sources. No cookies, consent banner or analytics library is required for the proposed no-tracking implementation. If analytics is added later, review applicable privacy/consent requirements separately.

## 8. SEO and social metadata

Canonical URL: `https://www.sberex.com/`. Title: `Sberex — DeFi Analytics, Portfolio Intelligence & Risk Management`.

Meta description: `Analyze DeFi portfolios, monitor liquidation risk, compare lending markets and understand yield opportunities with Sberex and DeFiMon.`

Example head (adjust approved asset paths before deployment):

```html
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Sberex — DeFi Analytics, Portfolio Intelligence &amp; Risk Management</title>
  <meta name="description" content="Analyze DeFi portfolios, monitor liquidation risk, compare lending markets and understand yield opportunities with Sberex and DeFiMon.">
  <link rel="canonical" href="https://www.sberex.com/">
  <meta name="theme-color" content="#FFFFFF">
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Sberex">
  <meta property="og:title" content="Sberex — Decentralized Finance Intelligence">
  <meta property="og:description" content="Understand your DeFi portfolio, monitor risk and discover opportunities with DeFiMon.">
  <meta property="og:url" content="https://www.sberex.com/">
  <meta property="og:image" content="https://www.sberex.com/assets/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Sberex and DeFiMon — decentralized finance intelligence">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:site" content="@sberex">
  <meta name="twitter:title" content="Sberex — Decentralized Finance Intelligence">
  <meta name="twitter:description" content="Understand your DeFi portfolio, monitor risk and discover opportunities with DeFiMon.">
  <meta name="twitter:image" content="https://www.sberex.com/assets/og-image.png">
  <meta name="twitter:image:alt" content="Sberex and DeFiMon — decentralized finance intelligence">
</head>
```

Use JSON-LD for the project/brand and product. Do not invent legal identity, address, reviews, rating, price or customer statistics.

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://www.sberex.com/#organization",
      "name": "Sberex",
      "url": "https://www.sberex.com/",
      "sameAs": ["https://x.com/sberex", "https://github.com/Sberex"]
    },
    {
      "@type": "WebSite",
      "@id": "https://www.sberex.com/#website",
      "name": "Sberex",
      "url": "https://www.sberex.com/",
      "publisher": {"@id": "https://www.sberex.com/#organization"}
    },
    {
      "@type": "WebApplication",
      "@id": "https://app.sberex.com/#application",
      "name": "DeFiMon",
      "url": "https://app.sberex.com/",
      "applicationCategory": "FinanceApplication",
      "operatingSystem": "Web browser",
      "publisher": {"@id": "https://www.sberex.com/#organization"},
      "description": "DeFi portfolio analytics, lending market research and risk monitoring."
    }
  ]
}
```

The GitHub organization/profile URL in `sameAs` is inferred from the supplied repository; verify it is the official profile before release, otherwise omit it. The supplied X account must be retained. Add `robots.txt` allowing public production crawling and referencing `https://www.sberex.com/sitemap.xml`; sitemap includes only canonical public landing URL. Block indexing of preview deployments where supported. Social image must exist, be locally hosted, and return HTTP 200 before publication.

## 9. Performance, security and hosting

Targets (not guarantees): Lighthouse mobile performance ≥95, accessibility ≥95 with no known critical accessibility violations, best practices ≥95, SEO ≥95, measured using a production-equivalent build. Aim for LCP ≤2.5 s, CLS ≤0.1 and INP ≤200 ms where sufficient field data exists; lab test LCP/CLS and interaction behavior. Keep initial compressed HTML/CSS/JS below 100 KB excluding fonts and imagery, and first-view assets preferably under 500 KB total. Avoid render-blocking third-party resources; define image sizes, use WebP/AVIF where appropriate, lazy-load below-fold images, do not lazy-load an LCP hero image. Prefer zero JS or very small JS and no data fetches. Cache fingerprinted assets; use a short cache policy for HTML and verify deployment invalidation.

Hosting: use existing public hosting if available or a separate GitHub Pages/static deployment. Inspect actual hosting and DNS before implementing a deployment plan. `www.sberex.com` is the proposed canonical host; configure HTTPS and, if authorized, redirect apex `sberex.com` to `www.sberex.com` preserving path/query. Verify existing redirects, certificates, DNS and other services first. Never modify the `app.sberex.com` DNS or service configuration as part of this task. No production DNS change or deployment without explicit authorization. If existing hosting uses GitHub Pages, configure the custom domain in the correct separate Pages target/repository; ensure workflow and CNAME settings do not conflict with the application's deployment. Provide preview URL or local static build for review first.

Where hosting supports it, use appropriate security headers (e.g. restrictive CSP permitting only required self-hosted resources, Referrer-Policy, X-Content-Type-Options, clickjacking protection). Verify JSON-LD and any inline styles/scripts are compatible with the CSP. Do not introduce broader domain security settings such as HSTS includeSubDomains without reviewing all subdomains. Document host-specific limitations rather than claiming unsupported headers.

## 10. Implementation plan and acceptance criteria

### Delivery sequence

1. Inspect existing landing hosting, approved wordmark/assets and current DeFiMon coverage; create a separate branch/target. Record unresolved deployment assumptions.
2. Implement semantic page structure and exact copy, shared visual tokens, responsive navigation and CTA links.
3. Add the labeled Institutional preview, feature cards, network/protocol coverage, principles, community and footer.
4. Add SEO metadata, social preview, favicon, sitemap and robots configuration. Run performance, accessibility, visual and link tests.
5. Deliver a static preview/build, desktop and mobile screenshots, test results and deployment/rollback instructions. Deploy only after approval.

### Required acceptance checklist

- [ ] Single English-language landing document with all ten sections, one H1, semantic landmarks and working section anchors.
- [ ] Sberex umbrella identity and DeFiMon flagship product are clearly distinguished; correct primary tagline and Institutional palette.
- [ ] All Launch App / Launch DeFiMon links open `https://app.sberex.com/` with or without JavaScript.
- [ ] X links in header, community and footer all open `https://x.com/sberex`, with safe external-link attributes and accessible names.
- [ ] GitHub links use the exact repository URL; no fabricated destinations or dead controls.
- [ ] Preview is explicitly illustrative or an approved sanitized screenshot, with no private wallet details, unverifiable performance or fake live indicators.
- [ ] All public feature and coverage claims are checked against the deployed application/release candidate; integration scope and data limitations disclosed.
- [ ] Portfolio lookup described accurately as read-only; public Cookbook/wallet-reference disclosure visible; separate transaction functionality not misrepresented.
- [ ] Header and mobile menu support keyboard, touch, Escape, accessible labels and focus; all internal anchor links work.
- [ ] Test widths 320, 390, 768, 1024, 1440 and 1920 px with no document overflow or obscured CTAs; verify at 200% zoom.
- [ ] Confirm contrast, focus, accessible headings/links, image text alternatives, reduced-motion behavior and WCAG AA target using automated and manual checks.
- [ ] No wallet connection, on-chain read, backend, third-party embed, trackers or unexpected network requests; page still works when the app backend is unavailable.
- [ ] Canonical URL, title, description, Open Graph, X metadata, JSON-LD, favicon, robots and sitemap present; referenced assets resolve and social preview is correct.
- [ ] Validate HTML, check console errors and network requests, test all links, run Lighthouse or equivalent production-build audits and record actual scores.
- [ ] Use existing application tests if modifying the shared repository; verify the application build, route behavior and deployment artifacts are unchanged by the landing build.
- [ ] No unapproved production changes. Provide preview, screenshots, changed-file list, test results, hosting instructions, rollback procedure and any limitations.

## 11. Ready-to-use coding-agent instruction

> Implement the one-page Sberex / DeFiMon landing site exactly as specified in `docs/landing-page-specification.md` (or the supplied Markdown file). Use the Institutional Finance visual system and the English copy provided. Preserve Sberex as the umbrella brand and DeFiMon as the flagship product. Include the official application link `https://app.sberex.com/`, official X account `https://x.com/sberex` in the header, community section and footer, and GitHub repository `https://github.com/Sberex/DeFiMon`. Verify current deployed feature/coverage claims. Make a fast, responsive and accessible standalone static site without wallet connection, blockchain requests, trackers or external social embeds. Use an explicitly labeled illustrative dashboard preview unless an approved actual screenshot is available. Do not modify the existing application or its hosting/DNS. Implement on a separate branch or deployment target, run the specified acceptance checks, provide screenshots at 1440 and 390 px, test results and deployment instructions. Do not deploy or change DNS without approval.

## 12. Assumptions and exclusions

This specification carries forward the previously selected Sberex brand architecture and Institutional View visual direction. It uses previously reviewed DeFiMon feature and network coverage, not a new live inspection of `www.sberex.com` or the deployed application. Hosting provider, DNS configuration, legal terms, approved brand artwork, current release feature list and actual dashboard screenshot need validation by the implementer before production publication. The scope is the landing-page specification only; no source files in the repository were modified and no website was deployed. The CSS dimensions, layout, static architecture and same-tab application CTA are proposed design decisions. Dark mode, localization, blog, CMS, wallet search on the landing page, customer analytics and additional product pages are deliberately excluded from v1.
