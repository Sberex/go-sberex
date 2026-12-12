# Landing verification — 12 December 2026

## Production-equivalent local audit

Built with `python3 landing/build.py` and served from `landing/dist` over HTTP on localhost. Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) HeadlessChrome/156.0.0.0 Safari/537.36 / Playwright, Lighthouse 13.8.0 mobile defaults (simulated mobile throttling), axe-core and html-validate were used. These are lab observations, not field-performance guarantees or a WCAG certification.

| Lighthouse category | Score |
| --- | ---: |
| Performance | 100 |
| Accessibility | 100 |
| Best practices | 100 |
| SEO | 100 |

Lab largest contentful paint: **0.9 seconds**; cumulative layout shift: **0**; total blocking time: **0 ms**. Field INP is not available for a new release. Initial HTML/CSS/JS compresses to **8,893 bytes** (gzip); HTML/CSS/JS plus fonts totals **95,943 bytes** uncompressed. Social artwork is not downloaded during page viewing.

## Functional and accessibility checks

- Widths **320, 390, 768, 1024, 1440 and 1920**: no horizontal document overflow, one H1, no browser console errors, no third-party requests. Initial desktop/mobile screenshots are included beside this report.
- 200% desktop zoom reflow equivalent tested at **720×450 CSS pixels** for a 1440×900 window; no overflow. No claim of a complete browser/OS zoom matrix.
- Mobile menu: open/close, Escape with return focus, section selection, outside click, accessible expanded state and touch-size toggle passed. Focus visibly outlined; keyboard can use section navigation and normal anchors.
- JavaScript disabled at mobile width: navigation remains visible, both Launch DeFiMon links remain normal working anchors.
- All four application links use https://app.sberex.com/ in the same tab. All X/GitHub links use official specified destinations, new-tab disclosure and `noopener noreferrer`.
- Automated axe full rule set: **zero violations**, 34 passing rules at 390px and 32 at 1440px. Text contrast, accessible names, semantic structure and landmarks included. Reduced-motion CSS disables transitions.
- html-validate: **zero errors/warnings** for production HTML. JSON-LD and CSP hash agree; no CSP console errors. All relative assets are local; no wallets, RPC, financial API, telemetry, cookies, local storage or third-party embed is used.
- Canonical, title/description, Open Graph, X metadata, JSON-LD, favicon, robots and sitemap validated. Original social PNG is **1200×630**. Public preview mode is noindex and has no CNAME.

## Content and link review

Network/protocol lists and feature names reviewed against the existing DeFiMon release source on 12 December 2026 (including Strategy Search, Savings Stablecoins, Cookbook and liquidity/utilization Alerts). No source or build artifact of DeFiMon was modified. The app and GitHub links returned HTTP 200. X rejects automated curl requests with HTTP 403; its exact user-supplied official URL is retained, without claiming automated account-content verification.

Dashboard figures are explicitly illustrative; net income/APR are mathematically consistent. Health-factor interpretation is labeled protocol-specific. No private wallets or live-user data appear. Public position snapshots, transaction-feature limitations and risk disclosures remain visible.

## Host limits

GitHub Pages manages cache and HTTP security headers. CSP and referrer policy are supplied as HTML metadata; unsupported server-header controls are documented in README. HTTPS and custom-domain build status are checked separately at publication. The apex sberex.com and app.sberex.com services are outside the landing deployment.
