# Archived releases

Sealed with the same age key as `backup/` (private key only on Jerrin's Mac and in the `SITE_BACKUP_KEY` secret).
Nothing here is published; the **Publish site** workflow only reads `backup/vector-1-site.tar.gz.age`.

| File | Release | What it holds |
| --- | --- | --- |
| `v1.0.33-style4.tar.gz.age` | v1.0.33 (tag `v1.0.33`, commit `8b525d8`), 6 Dec 2026 | The last release of the first design (Style 4, Deep Pine green): the 8 pages, pictures, fonts, parts guide, and `_source/` with the generator scripts. 84 files. |
| `v2.0.11-style5.tar.gz.age` | v2.0.11 (tag `v2.0.11`, commit `1100bb9`), 7 Dec 2026 | The last release of the second design (Style 5, Rivian-inspired, brand theme): `site/` with the 8 pages, pictures, fonts, parts guide and `_source/` (generator scripts, styles, content); `source/` with the picture overrides, the preview maker and the content extractor. 88 files. |

Open one: `age -d -i Vector-1-private-key.txt <file>.tar.gz.age | tar -xzf - -C <empty folder>`
