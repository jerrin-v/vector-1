# Jerrin Varghese — Vector 1 (password-protected preview)

Website: **https://jerrin-v.github.io/vector-1/**

A private preview of the Vector 1 product website. It opens only with the password. Internal preview, not for public release.

## Latest updates

The last 3 updates pushed here, newest first.

<!-- latest-updates:start -->
| Updated | Change | Version | Commit |
| --- | --- | --- | --- |
| Wed 02 Dec 2026, 5:56:11 PM UAE<br><sub>Wed 02 Dec 2026, 1:56:11 PM UTC</sub> | Headings centred on every page, Home included; smaller gap above page titles | v1.0.18 | [`19f1043`](https://github.com/jerrin-v/vector-1/commit/19f1043ff4c5af382d4d65a68c59760aed29a347) |
| Wed 02 Dec 2026, 5:40:39 PM UAE<br><sub>Wed 02 Dec 2026, 1:40:39 PM UTC</sub> | Software page added after Applications; no text larger than 160 px on big screens | v1.0.17 | [`dbe5a8a`](https://github.com/jerrin-v/vector-1/commit/dbe5a8af377027109fb4b27caebceff92dddbf05) |
| Wed 02 Dec 2026, 1:44:45 PM UAE<br><sub>Wed 02 Dec 2026, 9:44:45 AM UTC</sub> | One style only (Style 4): other styles and the style switch removed, password screen restyled to match | v1.0.16 | [`5a36733`](https://github.com/jerrin-v/vector-1/commit/5a3673314fc8c3b77e3774da696b017da0aec3c3) |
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
