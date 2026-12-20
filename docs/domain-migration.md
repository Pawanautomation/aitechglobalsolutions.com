# Domain migration: aitechglobalolutions.com → aitechglobalsolutions.com

Branch: `fix/correct-domain-and-business-email`
Canonical URL: `https://aitechglobalsolutions.com` (non-www). `www` redirects to it.

**Architecture decision (2026-12-20):** IONOS stays the registrar **and** DNS provider. Both business addresses already forward through IONOS. GitHub Pages hosts the website. SMTP2GO sends outgoing mail (setup pending). Cloudflare is **not** used.

> Merging this branch to `main` switches the GitHub Pages custom domain, because the `CNAME` file sets it.
> Change the IONOS DNS records (section 5) first, or at the same time.

---

## 1. Existing architecture (inspected 2026-12-20)

| Area | Finding |
|---|---|
| Stack | Static HTML + Tailwind CSS 3.4.17 (compiled to `assets/css/styles.css`). Shared head/header/footer are copied into pages by `tools/sync-layout.py`. |
| Repository | `https://github.com/Pawanautomation/aitechglobalsolutions.com` (renamed from `aitechglobalolutions.com` on 2026-12-20; GitHub redirects the old URL), owner **`Pawanautomation`** (a personal user account, not an org). Public. Default branch `main`. |
| Access | Account `pawanuk` is a collaborator with push rights but **not admin**. Pages settings (custom domain, Enforce HTTPS) and domain verification must be done signed in as **`Pawanautomation`**. |
| Hosting / deploy | GitHub Pages, "legacy" Jekyll build from `main`, folder `/`. Every push to `main` redeploys. No GitHub Actions workflows. |
| Pages domain (before) | `aitechglobalolutions.com`, HTTPS enforced, certificate for apex + www. |
| Old domain (now) | **No longer under your control.** It resolves to a parking IP on `a/b.ns36.de` nameservers and 301-redirects to a Sedo "domain for sale" page. Because Pages still has it as the custom domain, the repo's `github.io` address also redirects there. **The live site is currently unreachable.** |
| New domain DNS (IONOS) | A `@` → `217.160.0.31`, AAAA `@` → `2001:8d8:100f:f000::200` (IONOS default/parking page). MX `mx00.ionos.co.uk` and `mx01.ionos.co.uk` (priority 10). TXT `v=spf1 include:_spf-eu.ionos.com ~all`. No `www` record found. |
| Email | `info@` and `hr@aitechglobalsolutions.com` forward through IONOS (configured outside the repo). The site showed no addresses before this change. |
| Contact form | `contact.html` posts to Web3Forms with a public access key. The delivery inbox is set in the Web3Forms account, not in the repo. |
| CI/CD, tests | None. Build = `npm run build`. |
| Secrets | None in tracked files. `notes/` and `peer-review/` are git-ignored. |

## 2. Changes implemented

- Replaced every old-domain reference with `aitechglobalsolutions.com`: CNAME, `_config.yml`, `robots.txt`, `sitemap.xml`, canonical + `og:url` tags (generated from `SITE` in `tools/sync-layout.py`), the contact-form subject, `package.json` name, README and `index.html.backup`.
- Business email (plain `mailto:` links; no private address anywhere):
  - Footer (every page): `info@aitechglobalsolutions.com`
  - Contact page: "Email us" block with `info@` (general) and `hr@` (recruitment)
  - Careers page: text + button go to `hr@aitechglobalsolutions.com`
  - Privacy page: data requests via `info@` or the contact page
- Home page: `Organization` JSON-LD with url, logo, email and two contactPoints.
- `_config.yml`: `docs` excluded so this document is not published.

There are no API endpoints, CORS, auth callbacks, env files, CI workflows or deploy scripts to update.

## 3. Files modified

`CNAME`, `_config.yml`, `robots.txt`, `sitemap.xml`, `package.json`, `README.md`, `tools/sync-layout.py`, `partials/footer.html`, `index.html`, `services.html`, `our-work.html`, `about.html`, `careers.html`, `contact.html`, `privacy.html`, `404.html`, `index.html.backup`, plus new `docs/domain-migration.md`.

## 4. GitHub Pages configuration required (signed in as `Pawanautomation`)

1. **Verify the domain:** profile picture → **Settings → Pages → Add a domain** → `aitechglobalsolutions.com`. GitHub shows a TXT record. Add it at IONOS (5a), then click **Verify**. Keep the record afterwards.
2. **Change the IONOS DNS records** in 5a.
3. **Merge the PR** into `main`. The `CNAME` file sets the custom domain. In repo **Settings → Pages**, confirm the custom domain is `aitechglobalsolutions.com` and the DNS check passes. If it does not update, type it in and save.
4. When the certificate is ready, tick **Enforce HTTPS**. GitHub says this can take up to 24 hours.
5. GitHub redirects `www` → apex automatically when the apex is the custom domain and both records exist.

## 5. DNS records at IONOS

### 5a. Website (GitHub Pages)
Source: [GitHub Docs: Managing a custom domain](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site) and [Verifying your custom domain](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/verifying-your-custom-domain-for-github-pages).

**Remove** (IONOS defaults; GitHub says to remove default records):

| Type | Host | Value |
|---|---|---|
| A | `@` | `217.160.0.31` |
| AAAA | `@` | `2001:8d8:100f:f000::200` |
| any A/AAAA/CNAME | `www` | if IONOS shows one |

**Add:**

| Type | Host | Value |
|---|---|---|
| A | `@` | `185.199.108.153` |
| A | `@` | `185.199.109.153` |
| A | `@` | `185.199.110.153` |
| A | `@` | `185.199.111.153` |
| AAAA | `@` | `2606:50c0:8000::153` |
| AAAA | `@` | `2606:50c0:8001::153` |
| AAAA | `@` | `2606:50c0:8002::153` |
| AAAA | `@` | `2606:50c0:8003::153` |
| CNAME | `www` | `pawanautomation.github.io` (the owner's user domain, **without** the repo name) |
| TXT | `_github-pages-challenge-Pawanautomation` | value shown by GitHub in step 4.1 |

If IONOS will not let you edit the `@` A/AAAA records, the domain is probably still attached to an IONOS website or parking product. In **Domains & SSL → (domain) → DNS / Usage**, choose to use your own DNS records or an external target. Do not change the MX or TXT records while doing this.

### 5b. Email: preserve as-is

Leave these records unchanged. They carry the IONOS forwarding for `info@` and `hr@`:

| Type | Host | Value |
|---|---|---|
| MX | `@` | `mx00.ionos.co.uk` (10) |
| MX | `@` | `mx01.ionos.co.uk` (10) |
| TXT (SPF) | `@` | `v=spf1 include:_spf-eu.ionos.com ~all` |

Also keep any other IONOS mail records you see, such as `autodiscover`, DKIM or `_dmarc`. Only the queries above were checked.

### 5c. Outgoing mail: SMTP2GO (pending)
SMTP2GO's documentation could not be read for this migration (HTTP 403), so **no values are given**. In SMTP2GO → **Sending → Verified senders → Sender domains**, add `aitechglobalsolutions.com` and copy the exact records it shows into IONOS (account-specific CNAMEs for DKIM and return-path).

If SMTP2GO asks for an SPF include, **merge** it into the existing record. Never add a second SPF record. For example: `v=spf1 include:_spf-eu.ionos.com include:<value-from-SMTP2GO> ~all`.

Add DMARC (`_dmarc` TXT) only after SPF and DKIM pass. Start with `p=none`.

## 6. External configuration still pending

| # | Where | What |
|---|---|---|
| 1 | GitHub (as `Pawanautomation`) | Domain verification (4.1). |
| 2 | IONOS DNS | Records in 5a; keep 5b unchanged. |
| 3 | GitHub | Merge the PR, confirm the custom domain, Enforce HTTPS (4.3–4.4). |
| 4 | SMTP2GO | Account, sender domain (5c), SMTP user. Credentials go **only** into Thunderbird, never into this repo. |
| 5 | Thunderbird | Identities `info@` and `hr@`, using the SMTP server and port from the SMTP2GO dashboard. |
| 6 | Web3Forms | Change the form's website URL to `aitechglobalsolutions.com/contact`. Optionally deliver to `info@aitechglobalsolutions.com`. |
| 7 | Google Search Console (optional) | Add the new domain and submit `https://aitechglobalsolutions.com/sitemap.xml`. |

### Old domain and 301 redirects
A path-preserving 301 needs control of the old domain's DNS. `aitechglobalolutions.com` is now parked and offered for sale on Sedo, so **redirects cannot be set up**. Old links will land on the Sedo page.
If you buy it back, point its DNS to a redirect service that supports path-preserving 301s (for example, IONOS domain forwarding if it keeps the path, which you would need to confirm). Send `https://aitechglobalolutions.com/<path>` to `https://aitechglobalsolutions.com/<path>`. Do **not** add it back to GitHub Pages, which serves one custom domain per repo.
Update any links you control (LinkedIn, CV, email signatures, directories) to the new domain.

## 7. Deployment instructions

1. Review the PR. Run `npm run build` locally; it must leave `git status` clean.
2. Do sections 4.1 and 5a.
3. Merge the PR into `main`. GitHub Pages redeploys within minutes.
4. Do sections 4.3–4.4, then the post-go-live checklist below.

## 8. Validation checklist

Done locally:
- [x] `npm run build` succeeds and is idempotent
- [x] No test suite exists
- [x] Internal links and `#anchors` resolve on all pages
- [x] All `mailto:` links are `info@`/`hr@aitechglobalsolutions.com`
- [x] Home page JSON-LD parses as valid JSON
- [x] `git grep -i aitechglobalolutions` → no matches in tracked files (this document mentions the old domain on purpose)
- [x] No Gmail address, SMTP credentials or passwords in tracked files

After go-live:
- [ ] `https://aitechglobalsolutions.com` loads with a valid certificate
- [ ] `http://…` and `https://www.…` 301 to `https://aitechglobalsolutions.com/`
- [ ] `https://pawanautomation.github.io/aitechglobalsolutions.com/` redirects to the new domain
- [ ] Settings → Pages: DNS check successful, Enforce HTTPS ticked
- [ ] `/robots.txt`, `/sitemap.xml` and page canonicals show the new domain
- [ ] Contact form message arrives (subject "New enquiry from aitechglobalsolutions.com")
- [ ] Mail to `info@` and `hr@` still forwards after the DNS change (MX untouched)
- [ ] Mail sent via SMTP2GO passes SPF and DKIM (Gmail → "Show original")

## 9. Rollback

- **Before merge:** close the PR. Nothing live changes.
- **After merge:** revert the merge commit on `main` and push. Restoring the old `CNAME` is not useful, because the old domain is no longer yours. Instead, in Settings → Pages, clear the custom domain so the site serves at `https://pawanautomation.github.io/aitechglobalsolutions.com/`.
- **DNS:** screenshot the IONOS DNS page before editing. To roll back, restore A `217.160.0.31` and AAAA `2001:8d8:100f:f000::200` and remove the GitHub records. Never touch MX/SPF.

## Appendix: leftover published files (reviewed 2026-12-20, not deleted)

| File | Contents | Sensitive? | Obsolete? |
|---|---|---|---|
| `alt.html` | Standalone logo-draft page (inline SVG) | No | Yes: design draft, publicly reachable |
| `alt1.html` | Bare SVG of an animated logo draft, saved as `.html` | No | Yes |
| `index copy.html` | Older version of the home page (Dec 2024): old nav, case-study text, loads the Tailwind CDN script | No (no emails, phones, keys) | Yes: duplicate content indexable by search engines, outdated messaging |
| `index.html.backup` | Older home page; canonical tag points at the home page; references missing `/assets/images/hero-image.jpg`; loads the Tailwind CDN script | No | Yes: served as a download, not a page |

Recommendation: delete all four in a follow-up commit, after this PR is merged.
