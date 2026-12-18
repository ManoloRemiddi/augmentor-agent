<!-- Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0 -->

# Debian packages: development preview

The 0.2.18 candidate targets Debian 13 amd64. Click the version in Settings for [verified downloads](PREVIEW-UPDATES.md). New profiles use DSH.
Existing engine selections are preserved. The Desktop and
Browser offer Handy dictation and text replies. See the [agent handoff](AGENT-HANDOFF.md)
for release gates and [desktop control](DESKTOP-CONTROL.md) for platform limits.

## Components

- `augmentor-runtime`: shared services, DSH adapters, the Chromium native companion
  and application code. It includes DSH, Pi, a hash-pinned Node executable and locked npm
  dependencies. Requires Python and the declared system C/C++ libraries, not
  system Node/npm or Qt. Registers the host for conventional Chrome/Chromium.
- `augmentor-desktop`: launcher, application-menu entry and desktop dependencies.
  Depends on the identical runtime package version. Uses Debian's separately
installed, replaceable PySide6/Qt libraries.

Application code resides in `/usr/lib/augmentor`. It is read-only to an ordinary
user; configuration, prompts, conversations and logs remain in user directories.
The existing `augmentor-pi` user-state names remain compatible. This candidate is still under test.

The packaged desktop uses `com.augmentor.Agent.desktop`. In KDE, save a show/hide
key in **Settings** to create its user launcher entries and activate the binding.
The [lifecycle guide](LIFECYCLE.md) covers migration of recognized legacy user
entrypoints, owned shortcut removal, updates and rollback.

## Build and check

```sh
npm ci --ignore-scripts
npm run check
npm run build
npm ci --prefix apps/mobile --ignore-scripts
npm --prefix apps/mobile run build
python3 scripts/package-debian.py
bash scripts/debian-package-proof.sh
```

The builder needs Python 3.11+, npm, a compatible Node and `dpkg-deb`; it targets
Linux amd64. `release/runtime.json` pins the embedded Node archive/checksum and
the Debian acceptance image. Build-time downloads are separate from installation.
Staging removes only the unused optional terminal clipboard and foreign esbuild
binaries/keyboard helpers, plus SDK sample applications; the Linux esbuild
executable stays available for SDK extensions. It installs the reviewed Photon
rebuild, retaining image support and its transitive notices.

To reproduce that image module, install Rust 1.97.1 and its
`wasm32-unknown-unknown` target, then run `python3 scripts/build-photon.py`.
Source/CLI archive hashes, the Rust lock and paired output hashes are recorded
under `release/photon` and `vendor/photon-node/BUILD.json`. Rebuilds intentionally
require review before accepting changed dependencies, notices or binary hashes.

Artifacts and SHA-256 records are written under `outputs/debian/`. These checksums
detect corruption; an authenticated public update channel remains separate work.
Root CI retains its private package artifacts for 14 days.

The package proof uses Podman, or Docker with `AUGMENTOR_CONTAINER_ENGINE=docker`.
It starts a clean Debian userland, installs the runtime using its declared
dependencies, creates a separate ordinary user and confirms no system Node or Qt
is available. It verifies real Pi file execution against a local deterministic
model, shared prompts through native messaging, restart without replay and Stop.
It then installs the desktop, exercises the actual first-run form and a file task,
and verifies real KDE shortcut launch/hide/show before and after restarting the
shortcut service. It removes package-owned files while preserving user data. This
is separate from the [installed lifecycle proof](LIFECYCLE.md), which also covers
running-service refusal, migration, rollback, interruption and user integration
cleanup. Neither container proof is a full desktop VM certification.

## Preview installation

Install both local files through the distribution's package installer, or:

```sh
sudo apt install --reinstall ./augmentor-runtime_0.2.18_amd64.deb ./augmentor-desktop_0.2.18_amd64.deb
```

For a new managed DSH profile use Desktop on a system with a running systemd
user manager. Open Agent setup, start DSH and configure your own model.
The package includes no model weights. Existing working connections can
use the runtime package alone for Browser. The extension still needs
its [preview loading step](BROWSER-DISTRIBUTION.md); store publication remains
pending. Existing
user-level native-host registrations can override the new system registration;
use `augmentor-maintenance migrate` to migrate recognized registrations after
closing old components. Differing registrations are reported for review.
The package build/proof does not install or replace the developer's live app.

### Existing 0.2.13 complete preview 3 installations

The complete installer created a separate desktop selection for login and
shortcuts. Replacing the two Debian packages leaves that selection unchanged.
Keep the original verified 0.2.13 packages and back up your profile first.
Finish active work. Close the older Browser companion, Desktop and Remote.
Stop the external DSH service and run `augmentor-maintenance prepare` as
your ordinary desktop user. Keep these clients stopped through activation.

After installing both matching packages, run these steps as the original
desktop user, only for the standard complete installer paths shown here.
Stop if any step fails.

```sh
(
  set -eu
  app=/usr/lib/augmentor
  deploy=/usr/bin/augmentor-update
  data="$HOME/.local/share/augmentor"
  revision=$(python3 -c 'import json;print(json.load(open("/usr/lib/augmentor/release.json"))["source"]["commit"])')
  staged=$("$deploy" stage "$app" --source-ref "$revision" \
    --python "$data/python/bin/python" --node "$app/node/bin/node")
  "$deploy" activate "$staged"
  "$deploy" status
)
```

Check that the selected version is 0.2.18 before reopening. Restart DSH,
reload the unpacked extension, and check a saved chat in Desktop and Browser.
To undo a successful activation, close all clients again and save the path
of the selected 0.2.18 release shown by `/usr/bin/augmentor-update status`.
Restore **both** original 0.2.13 packages together. Run
`python3 -B "$staged/scripts/desktop-deployment.py" rollback` as the desktop
user, with `staged` set to that saved 0.2.18 directory. Check the selection
and restart DSH. If activation failed, first check whether the selection
changed. See [recovery](DESKTOP-DEPLOYMENTS.md#linux-package-and-client-checks)
for interrupted upgrades.

Maintainers can run `bash scripts/prove-complete-migration.sh` after building
the packages. The disposable Debian proof checks the original bundle hash,
starts a local DSH service, and verifies the selection and configuration
after upgrade and downgrade. It does not simulate a graphical login.

## Licenses and library replacement

Read **About & licenses** in the native app or `/usr/lib/augmentor/docs/LICENSING.md`.
The npm inventory/texts, upstream fallback notices, Node's full bundled notices
and a binary inventory are under `/usr/lib/augmentor/licenses/`. Each reviewed
binary records a hash; unknown native executables fail the build. Qt binaries
are supplied by Debian dependencies, not embedded inside our package.

Use `dpkg-query -W` to identify installed `python3-pyside6.*`, `libpyside6*`,
`libshiboken6*` and `libqt6*` versions. Their copyright/source information is under
`/usr/share/doc/`. With matching Debian source repositories enabled, `apt source`
can retrieve the corresponding `pyside6`, `qt6-base` and `qt6-svg` source packages;
select the source versions matching the installed binaries. Preserve the Debian
patches and build instructions when rebuilding those libraries.

Users may install rebuilt compatible system libraries, or set `AUGMENTOR_PYTHON`
to a Python environment with compatible replacement PySide/Qt libraries. The
application does not enforce original library hashes at runtime. Debugging
modifications, including the necessary reverse engineering, is permitted.

## Installed DSH acceptance

`scripts/debian-dsh-proof.sh` runs a separate ephemeral Debian container against
the selected package artifacts. Set `AUGMENTOR_DEBIAN_ARTIFACTS` to the artifact
directory, `AUGMENTOR_CONTAINER_ENGINE` to `docker` or `podman`, and
`AUGMENTOR_DSH_TEST_ROOT` to an installed DSH 0.1.5-rc.1 package directory containing
its `package.json`, `lib` and `node_modules`. The script verifies artifact hashes
and the host version before mounting that test host read-only.

The container installs the runtime and desktop packages, then runs setup,
questions, approvals and exact-edit acceptance as an ordinary user against the
installed adapter. It uses a deterministic local model and isolated DSH state.
This complements `scripts/debian-package-proof.sh`; it does not establish live
external-model behavior, KDE Wayland desktop control, reboot activation or
compatibility with other distributions.

`release/lifecycle-proof.py` additionally verifies an installed 0.2.7 → 0.2.8
transition in a disposable container or marked test VM. Against Debian candidate
4, it passes active-task refusal, upgrade/rollback, interrupted configuration,
legacy integration migration, removal and reinstall with retained conversations,
shared prompts and custom improvement instructions. It verifies no automatic
model replay. Evidence is recorded in
`outputs/cross-platform/linux-lifecycle-027-to-028.log`; actual reboot and KDE
Wayland acceptance remain separate requirements.

Candidate 4 now also passes `scripts/vm-acceptance.py` in the preserved test VM's
isolated copy-on-write overlay: Plasma Wayland with the app rendered through
XWayland, hardware-key shortcut launch/hide/show, actual guest reboot, automatic
shortcut restoration and owned-shortcut removal. The run includes first-run file
work and six clipboard/scroll cases. Evidence:
`outputs/cross-platform/linux-wayland-reboot-4.log`. Current-artifact desktop
capture/input/Stop acceptance remains separate.

### Retained deployment checks in development

The deployment helper now checks the selected inventory before replacing it and
checks the retained inventory again after the connected rollback probe. A missing
manifest on an inventoried release or a change to its fixed deployment fields
blocks the switch. The shared store remains governed by its separate binding.

For offline rehearsals, `services/dsh/product_binding.py` prepares a change to
one explicitly identified product module path in a Cordis insert. It accepts
block or flow mappings and preserves the surrounding bytes. It neither writes
the profile nor establishes ownership of custom presets. Keep the existing
preservation review, stopped-service checks and backup requirements. An edited
Desktop or Browser preset still requires independent preservation review.

On 16 December, a disposable Debian 13 rehearsal used the development helper
with the published 0.2.13 and 0.2.14 packages. It refused rollback with the newer
packages in place and restored the old selection after the paired downgrade.
A separate offline rehearsal used 0.2.8 packages, a 0.2.11 personal Desktop
build and synthetic DSH settings. It exercised the product path change in both
directions. Neither run establishes reboot or real profile compatibility.

### DSH configuration directory preflight

The development preservation transaction now checks all four destination
parents before preparing backups, before fencing startup and again before
applying changes. Older Browser installations can have a group-writable
`browser` or `browser/dist` directory. Earlier builds could discover this
after blocking startup or replacing another file. The updater does not change
permissions itself. Confirm ownership and intended access before removing
group write on private folders. Retain the original modes for recovery.

The December 16 regression reproduced a partial write before the fix. On
Linux, 34 preservation tests and 57 client publication, archive and data
adoption tests passed with the change. A private profile copy also passed
configuration apply and exact reversal with three unchanged shared databases.

### Version changes and Office staging

The source-built Office entry includes copies of the root package manifest and
lockfile. After a product version bump, rebuild the entry and compare every file
against the entryPackage hashes in `release/office-engine-linux-wasm.json`.
For a version-only change, verify that reversing the version edits reproduces
both previous files byte for byte and that reversing their two hashes reproduces
the previous `SOURCE.json`. Update only those three pins. Run the Office packaging
tests and stage the Debian package with system Office before release.
