# Jerrin Varghese — Vector 1 (password-protected preview)

Website: **https://jerrin-v.github.io/vector-1/**

A private preview of the Vector 1 product website. It opens only with the password. Internal preview, not for public release.

## Latest updates

The last 3 updates pushed here, newest first.

<!-- latest-updates:start -->
| Updated | Change | Version | Commit |
| --- | --- | --- | --- |
| Wed 02 Dec 2026, 12:14:32 PM UAE<br><sub>Wed 02 Dec 2026, 8:14:32 AM UTC</sub> | Add Style 4: own Deep Pine palette, Inter Tight, right-side menu, pinned dark run stage, feature accordion | v1.0.12 | [`2933c5e`](https://github.com/jerrin-v/vector-1/commit/2933c5e5d5ea74f17aae697d9f0eab1913f351f9) |
| Wed 02 Dec 2026, 11:33:43 AM UAE<br><sub>Wed 02 Dec 2026, 7:33:43 AM UTC</sub> | Style 3: pinned run sequence, large image band, half-screen feature panels, opening panels, application blocks | v1.0.11 | [`cc106d0`](https://github.com/jerrin-v/vector-1/commit/cc106d0101a8880a29e35e9cfdf2d4bf641904a6) |
| Wed 02 Dec 2026, 11:08:34 AM UAE<br><sub>Wed 02 Dec 2026, 7:08:34 AM UTC</sub> | Style 3: half-screen text banners, full-screen image banners, ruled number band | v1.0.10 | [`f5fa784`](https://github.com/jerrin-v/vector-1/commit/f5fa784c97ed5eb3a7dd1b45bf98f489a026ffd0) |
<!-- latest-updates:end -->

## Open it

1. **Open the website** above in Chrome, Edge, Firefox or Safari.
2. **Enter the password.** The pages are unlocked in your browser and stay open on that device.
3. **Pick a design.** The Contact page has a switch between the website styles; the choice is remembered on that device.

## What is here

- `index.html` — the password page.
- `sw.js` — unlocks the pages and pictures in the browser after the right password.
- `d/` — the website, sealed (AES-256-GCM; the key is made from the password with PBKDF2-SHA256, 600,000 rounds). Nothing in it can be read without the password.
- `a/` — the font and picture used by the password page.
- `tools/` — seals a new version of the site and keeps the table above up to date.

The password is not stored in this repository. The plain website files are never committed.
