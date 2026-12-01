# vector-1

Private preview. Not for public release.

The site content in `d/` is encrypted (AES-256-GCM, key derived from a password with
PBKDF2-SHA256, 600,000 rounds). `index.html` asks for the password and `sw.js` decrypts
the pages and images in the browser. The password is not stored in this repository.

To publish an updated site: `SITE_PASSWORD='...' python3 tools/encrypt.py <site-folder> .`
then commit and push. Never commit the plain site folder.
