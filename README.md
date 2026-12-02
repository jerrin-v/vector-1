# Jerrin Varghese — Vector 1 (password-protected preview)

Website: **https://jerrin-v.github.io/vector-1/**

A private preview of the Vector 1 product website. It opens only with the password. Internal preview, not for public release.

## Latest updates

The last 3 updates pushed here, newest first.

<!-- latest-updates:start -->
| Updated | Change | Version | Commit |
| --- | --- | --- | --- |
| Wed 02 Dec 2026, 8:06:53 PM UAE<br><sub>Wed 02 Dec 2026, 4:06:53 PM UTC</sub> | No key in the repo: keys/ removed, the seal script takes the key from outside the repo | v1.0.25 | [`4452c8d`](https://github.com/jerrin-v/vector-1/commit/4452c8d00a7f0b18c90beac95539a5ffb5d9e879) |
| Wed 02 Dec 2026, 7:47:52 PM UAE<br><sub>Wed 02 Dec 2026, 3:47:52 PM UTC</sub> | Sign-in list rules like the other repos (notes, empty lines, line-numbered errors); sign-in page mentions the user name | v1.0.24 | [`3121bfa`](https://github.com/jerrin-v/vector-1/commit/3121bfa63dc6870bc027ba8ed8a81f05d27e526b) |
| Wed 02 Dec 2026, 7:40:22 PM UAE<br><sub>Wed 02 Dec 2026, 3:40:22 PM UTC</sub> | Sealed with age like the other repos: website in backup/, published by a workflow from the SITE_BACKUP_KEY and SITE_USERS secrets; sign-in with user name and password, no password in the repo | v1.0.23 | [`e4c9458`](https://github.com/jerrin-v/vector-1/commit/e4c94586a661a234b7131d9c68540ed8e5d98871) |
<!-- latest-updates:end -->

## Open it

1. **Open the website** above in Chrome, Edge, Firefox or Safari.
2. **Sign in** with your user name and password. The pages are unlocked in your browser and stay open on that device.

## Update it

1. **Ask Claude for the change.** Nothing is pushed here before Jerrin says "Push".
2. The new website is sealed into `backup/` and pushed. The **Publish site** workflow puts it online a minute or two later.
3. The update shows in the table above.

## What's in this repo

- `backup/` — the website, sealed with [age](https://age-encryption.org), and the build it holds.
- `index.html`, `sw.js`, `a/` — the sign-in page and the script that unlocks the pages in the browser.
- `tools/` — seals a new version, encrypts the website for the sign-ins, and keeps the table above up to date.
- `.github/workflows/publish.yml` — opens the backup with the `SITE_BACKUP_KEY` secret, encrypts it for the sign-ins in the `SITE_USERS` secret and publishes it to GitHub Pages.

No key, no password and no plain website file is stored in this repo. **If the website is ever gone, see [RESTORE.md](RESTORE.md).**

---

© 2026 Jerrin Varghese. All rights reserved.
