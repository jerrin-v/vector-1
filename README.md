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
2. **Enter the password.** The pages are unlocked in your browser and stay open on that device.

## What is here

- `index.html` — the password page.
- `sw.js` — unlocks the pages and pictures in the browser after the right password.
- `d/` — the website, sealed (AES-256-GCM; the key is made from the password with PBKDF2-SHA256, 600,000 rounds). Nothing in it can be read without the password.
- `a/` — the font and picture used by the password page.
- `tools/` — seals a new version of the site and keeps the table above up to date.

The password is not stored in this repository. The plain website files are never committed.
