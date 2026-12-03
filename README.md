# Jerrin Varghese — Vector 1 (password-protected preview)

Website: **https://jerrin-v.github.io/vector-1/**

A private preview of the Vector 1 product website. It opens only with the password. Internal preview, not for public release.

## Latest updates

The last 3 updates pushed here, newest first.

<!-- latest-updates:start -->
| Updated | Change | Version | Commit |
| --- | --- | --- | --- |
| Thu 03 Dec 2026, 11:08:44 AM UAE<br><sub>Thu 03 Dec 2026, 7:08:44 AM UTC</sub> | One fixed page margin, no line before hero tags, phone heroes stacked with fixed gaps, smaller phone header; sign-in picture shadow no longer cut on phones | v1.0.28 | [`406b98b`](https://github.com/jerrin-v/vector-1/commit/406b98bbbdf752251e4949644778c399d2477adb) |
| Wed 02 Dec 2026, 8:27:59 PM UAE<br><sub>Wed 02 Dec 2026, 4:27:59 PM UTC</sub> | Sign-in page on phones: render on top, title, then the form in a bottom sheet | v1.0.27 | [`f0f4050`](https://github.com/jerrin-v/vector-1/commit/f0f405005c344109b45a001e9c1ef3396adc3c61) |
| Wed 02 Dec 2026, 8:24:50 PM UAE<br><sub>Wed 02 Dec 2026, 4:24:50 PM UTC</sub> | Sign-in page: 50/50 layout, form left with stacked labels and fields, render on a light panel right | v1.0.26 | [`aa4d2bf`](https://github.com/jerrin-v/vector-1/commit/aa4d2bf231951f70e92486f9ea798564b10e132b) |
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
