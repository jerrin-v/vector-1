# Jerrin Varghese — Vector 1 (password-protected preview)

Website: **https://jerrin-v.github.io/vector-1/**

A private preview of the Vector 1 product website. It opens only with the password. Internal preview, not for public release.

## Latest updates

The last 3 updates pushed here, newest first.

<!-- latest-updates:start -->
| Updated | Change | Version | Commit |
| --- | --- | --- | --- |
| Mon 07 Dec 2026, 5:31:49 PM UAE<br><sub>Mon 07 Dec 2026, 1:31:49 PM UTC</sub> | v3.0.1: business product site (Vector 1, Solutions, Software, Service, Company, Request a quote) | v3.0.1 | `679f648` (old repo) |
| Mon 07 Dec 2026, 4:27:12 PM UAE<br><sub>Mon 07 Dec 2026, 12:27:12 PM UTC</sub> | v2.0.11: How a run works: card text aligned in every card (fixed 5:4 picture area) | v2.0.11 | `1100bb9` (old repo) |
| Mon 07 Dec 2026, 4:19:55 PM UAE<br><sub>Mon 07 Dec 2026, 12:19:55 PM UTC</sub> | v2.0.10: Applications panels: top gap matches side margin, panels at least half the screen tall | v2.0.10 | `3014e70` (old repo) |
<!-- latest-updates:end -->

## Versions

- **v1.0.33** (Sun 06 Dec 2026) — the last release of the first design (Style 4, Deep Pine green). Its website and generator code are kept sealed in [`backup/archive/`](backup/archive/) and the release is tagged [`v1.0.33`](https://github.com/jerrin-v/vector-1/tree/v1.0.33).
- **v2.0.11** (Mon 07 Dec 2026) — the last release of the second design (Style 5, Rivian-inspired, brand theme). Its website and generator code are kept sealed in [`backup/archive/`](backup/archive/) and the release is tagged [`v2.0.11`](https://github.com/jerrin-v/vector-1/tree/v2.0.11).
- **v2.0.1 – v2.0.11** — the second design.
- **v3.0.1 onwards** — the business product site: Vector 1, Solutions, Software, Service, Company and Request a quote. Version numbers follow [`tools/versions.txt`](tools/versions.txt).

## Open it

1. **Open the website** above in Chrome, Edge, Firefox or Safari.
2. **Sign in** with your user name and password. The pages are unlocked in your browser and stay open on that device.

## Update it

1. **Ask Claude for the change.** Nothing is pushed here before Jerrin says "Push".
2. The new website is sealed into `backup/` and pushed. The **Publish site** workflow puts it online a minute or two later.
3. The update shows in the table above.

## What's in this repo

- `backup/` — the website, sealed with [age](https://age-encryption.org), and the build it holds.
- `backup/archive/` — earlier releases, sealed the same way, with their generator code. Not published.
- `index.html`, `sw.js`, `a/` — the sign-in page and the script that unlocks the pages in the browser.
- `tools/` — seals a new version, encrypts the website for the sign-ins, and keeps the table above up to date.
- `.github/workflows/publish.yml` — opens the backup with the `SITE_BACKUP_KEY` secret, encrypts it for the sign-ins in the `SITE_USERS` secret and publishes it to GitHub Pages.

No key, no password and no plain website file is stored in this repo. **If the website is ever gone, see [RESTORE.md](RESTORE.md).**

---

© 2026 Jerrin Varghese. All rights reserved.
