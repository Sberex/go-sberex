# Sberex public landing page

Standalone, dependency-free promotional site for **https://www.sberex.com/**. DeFiMon remains at https://app.sberex.com/ in its own repository and Pages target. This directory does not build or modify the application.

## Build and preview

Requires Python 3 only. From the repository root:

```sh
python3 landing/build.py
python3 -m http.server 8766 --directory landing/dist
```

Open http://localhost:8766. `index.html`, `styles.css` and `main.js` also work directly as static source. `render.py` generates HTML from the supplied copy and `site-config.json`; edit the generator when changing copy. `build.py` fingerprints CSS, JavaScript and fonts, includes `.nojekyll` and the production CNAME, and writes `landing/dist/`. No dependency installation, environment secrets, API, wallet, cookies or trackers are needed. Fonts are locally hosted, with their SIL Open Font License notices.

For a separate public preview, use `python3 landing/build.py --preview`; this omits CNAME and blocks indexing. Never deploy preview output to the production domain.

## Coverage maintenance

`site-config.json` is the single source of truth for network/protocol labels. Review it against the deployed DeFiMon release before changing coverage. Last reviewed 12 December 2026: eight networks and twelve protocol families. The existing deployed application includes Savings Stablecoins, Leveraged Borrowing Strategy Search, Cookbook public position snapshots and configurable liquidity/utilization alerts. Claims intentionally exclude complete coverage, continuous monitoring guarantees and live-data guarantees.

The hero shows an actual DeFiMon screenshot (`assets/product/defimon-wallet-overview-{960,1440}.webp`, Wallet Overview of the app's built-in illustrative example at 1440×900, captured 16 December 2026). Its balances are fictional, no wallet address or live user data appears, and the caption says so. Retake it when the app's Wallet Overview changes noticeably: open app.sberex.com, choose *Explore an example*, scroll so the "Example only" banner sits under the top bar, capture 1440×900, and save WebP at quality 82 in both widths (about 70 KB and 37 KB).

## Deployment

Source branch: `landing-site` in Sberex/go-sberex. Publishing target: this repository's existing **gh-pages** branch, root, using GitHub Pages legacy publishing. The legacy Go source on master and legacy documentation/download paths on gh-pages are retained. The separate Sberex/DeFiMon Pages service, CNAME and DNS must not change.

1. Build and audit production output. Keep the existing published commit hash for rollback.
2. Copy `landing/dist/` into a clean gh-pages worktree root, retaining existing legacy subdirectories. Remove obsolete fingerprinted landing CSS/JS files only if desired; do not remove legacy documentation or downloads.
3. Commit and push gh-pages. Wait for GitHub Pages build success.
4. Confirm the repository's Pages custom domain is `www.sberex.com`, HTTPS is active, and `/`, `/assets/og-image.png`, `/robots.txt` and `/sitemap.xml` return 200.

DNS: `www.sberex.com CNAME sberex.github.io` (no proxy). `app.sberex.com` stays unchanged. The apex `sberex.com` retains its existing service; redirecting it is outside this release. If repository Pages settings cannot be updated by the GitHub integration, an administrator can set **Settings → Pages → Custom domain → www.sberex.com** and enable Enforce HTTPS once its certificate is ready. A committed CNAME is supplied for the existing legacy Pages publisher.

Do not assume a successful git push means DNS or HTTPS is ready; verify the public domain and the Pages API separately.

## Rollback

For content rollback, revert the landing publication commit on gh-pages and push; retain the domain CNAME when reverting to an earlier landing release. To restore the legacy homepage, restore `index.html` from the recorded pre-landing commit `fbddcea71`, keeping current domain settings unless an administrator deliberately changes them. Reverting a source-only commit does not republish the site. DNS changes are separate and should not touch app.sberex.com.

## SEO, security and hosting limitations

Canonical root, social metadata, 1200×630 local social image, JSON-LD, sitemap and robots are included. Preview builds are noindex. The static page has a restrictive meta CSP allowing local assets and same-origin connections only; it makes no data requests. JSON-LD is explicitly allowed by a SHA-256 CSP hash generated with the HTML. External destinations are normal user-initiated links with safe attributes, never embeds.

GitHub Pages controls caching and HTTP headers. Fingerprinted assets tolerate its cache; no custom HSTS, frame-ancestors, X-Content-Type-Options or server-side clickjacking header is claimed. Meta Referrer-Policy is provided. Configure additional headers only through a hosting layer supporting them, without changing all-subdomain security policy.

`docs/specification.md` is the supplied design document, not a separate authorization requirement. The user's explicit request to make and deploy this landing page authorizes this release. The reference shared chat exposes a placeholder only; implementation follows the attached complete specification.

## Verification and artwork

See `docs/verification.md` for actual test results and limits. Desktop/mobile screenshots are in `docs/screenshots/`. `docs/og.css` records the styling used to render the original social artwork in Chromium with the same local fonts. Network tiles show the official chain logos as inline SVGs from `assets/networks/<name>.svg` (sourced from the MIT-licensed `@web3icons/core` 4.0.62 branded network set; file name = network label in lower case with spaces as hyphens, e.g. `bnb-smart-chain.svg`). Add a logo file whenever a network is added to `site-config.json`. Protocol names remain plain text.
