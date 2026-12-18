<!-- Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0 -->

# Preview updates

Starting with the 0.2.18 candidate, click the version below your name in
Desktop Settings, or choose Support in Browser Settings. Browser shows the
loaded extension version and, when connected, the companion version. Older
installations need one manual upgrade to gain these controls.

**Check for updates** reads one signed list of releases for every supported
platform. Weekly checking is optional, shared by Desktop and Browser on this
computer, and off by default. It runs while the product is in use, without a
system scheduler. The site sees your IP address and a generic user agent.
Checks send no prompts, account identifiers, model names or session data.
GitHub and its download host receive the requested file names when you choose
to download. The browser and desktop use the same local update service.

**Download update** checks the release again and saves verified files in a
new folder under Downloads. Finish work, keep a backup and quit Augmentor
before installing. Follow the [Mac](https://augmentoragent.com/macos.html),
[Windows](https://augmentoragent.com/windows.html) or [Debian](LINUX-PACKAGES.md)
instructions. Do not mix versions. Reload the unpacked browser extension after
the companion upgrade. An operating system can still refuse an unsigned
installer. No automatic installer runs, changes security policy or closes a
conversation. The next update requires user approval.

## Release operator

Build all targets with the same product version. Qualify, publish and
download the artifacts independently before promoting them. The generator
requires the exact official repository and file names. A separate Mac tag is
supported for the original 0.2.17 preview.

Use owner-only files outside the repository for the two private Ed25519 keys.
Keep the spare offline. Never distribute a private key with the app, site,
logs, fixtures, GitHub Actions or release bundle. The operator runs the
following commands in a private shell. Define VERSION, STANDARD_TAG, MAC_TAG,
SCRATCH and SIGNING_KEY first.

```sh
gh release view "$STANDARD_TAG" --json assets,tagName > "$SCRATCH/desktop.json"
gh release view "$MAC_TAG" --json assets,tagName > "$SCRATCH/mac.json"
node scripts/sign-preview.mjs "$VERSION" "$SCRATCH/desktop.json" "$SCRATCH/mac.json" preview-1 "$SIGNING_KEY" > "$SCRATCH/preview.json"
```

Check the output against the independently downloaded digests. Publish only
the signed envelope at the website path `updates/preview.json`. Read it back
over HTTPS using a clean profile. Refresh before the 120-day expiry even
when no release has changed. Checks fail closed after expiry. Never republish
an older version. Clients retain the most recent signed issue time and
version. To rotate, sign with preview-2, qualify an updated application with
a new spare public key, and remove the retired public key. If a signing key
is compromised, pause the feed and distribute a manually verified replacement
application without that trusted key. A cached client cannot learn a key
revocation from an untrusted message.
