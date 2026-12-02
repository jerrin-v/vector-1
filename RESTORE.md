# Restore the Vector 1 website from this backup

The website is in `backup/vector-1-site.tar.gz.age`, sealed with [age](https://age-encryption.org).
To open it you need the private key (the `SITE_BACKUP_KEY` secret; a copy is on Jerrin's Mac, kept outside this repo).
Install age first: `brew install age` on a Mac, `apt-get install age` on Linux.

## 1. Open it on a computer

```sh
mkdir vector-1-site
age -d -i /path/to/vector-1-SITE_BACKUP_KEY.txt backup/vector-1-site.tar.gz.age | tar -xz -C vector-1-site
```

Open `vector-1-site/index.html` in a browser. Never commit the opened files back into this repo.

## 2. Publish it as a website again

The **Publish site** workflow does this after every push to main. A new repo or account needs, once:

- **Settings → Secrets and variables → Actions → New repository secret**
  - `SITE_BACKUP_KEY`: the whole private key file (the line starting `AGE-SECRET-KEY-`).
  - `SITE_USERS`: one `username:password` per line. Passwords at least 8 characters.
- **Settings → Pages → Build and deployment → Source: GitHub Actions.**

Then **Actions → Publish site → Run workflow**. Run it again after changing a sign-in.

## 3. Change it and seal it again

Change the opened folder, then seal it and push:

```sh
sh tools/pack.sh /path/to/vector-1-site
```

Sealing needs only the public key in `keys/backup-recipient.txt`.

## Lost the key?

The backup can't be opened without it, so keep a copy of the key file. With a readable copy of the website still at
hand, make a new key pair (`age-keygen -o key.txt`), put the new public key in `keys/backup-recipient.txt`, seal the
folder again and replace the `SITE_BACKUP_KEY` secret.
