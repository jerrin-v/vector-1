# Jerrin Varghese — Vector 1 (password-protected preview)

Website: **https://jerrin-v.github.io/vector-1/**

A private preview of the Vector 1 product website. It opens only with the password. Internal preview, not for public release.

## Latest updates

The last 3 updates pushed here, newest first.

<!-- latest-updates:start -->
| Updated | Change | Version | Commit |
| --- | --- | --- | --- |
| Wed 02 Dec 2026, 7:00:15 PM UAE<br><sub>Wed 02 Dec 2026, 3:00:15 PM UTC</sub> | Fix: parts guide download works on the locked site (file is fetched through the unlock worker and saved from memory) | v1.0.22 | [`78280dd`](https://github.com/jerrin-v/vector-1/commit/78280dd6914a3b74e74402513378589e03f0eafd) |
| Wed 02 Dec 2026, 6:56:11 PM UAE<br><sub>Wed 02 Dec 2026, 2:56:11 PM UTC</sub> | Parts guide PDF (12 pages, cover, every outside and inside part) with a download button in the Technology viewer | v1.0.21 | [`380b240`](https://github.com/jerrin-v/vector-1/commit/380b240b9dadaac5f3754e1e483bfc1142223961) |
| Wed 02 Dec 2026, 6:35:01 PM UAE<br><sub>Wed 02 Dec 2026, 2:35:01 PM UTC</sub> | Every page top like Home: full screen height, same title size, picture filling the space, scroll-down arrow; new Specifications title and picture; laptop in the Software page top | v1.0.20 | [`5402643`](https://github.com/jerrin-v/vector-1/commit/54026439ce1c97b32e1f286cafb115d67f9a90ab) |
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
- `keys/backup-recipient.txt` — the public key the backup is sealed with. It can seal, not open.
- `index.html`, `sw.js`, `a/` — the sign-in page and the script that unlocks the pages in the browser.
- `tools/` — seals a new version, encrypts the website for the sign-ins, and keeps the table above up to date.
- `.github/workflows/publish.yml` — opens the backup with the `SITE_BACKUP_KEY` secret, encrypts it for the sign-ins in the `SITE_USERS` secret and publishes it to GitHub Pages.

No password and no plain website file is stored in this repo. **If the website is ever gone, see [RESTORE.md](RESTORE.md).**

---

© 2026 Jerrin Varghese. All rights reserved.
