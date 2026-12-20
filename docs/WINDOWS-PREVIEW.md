<!-- Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0 -->

# Augmentor Agent for Windows — 0.2.19 preview candidate

This guide applies to the 0.2.19 installer. Check the version before using
these steps. For the previous release, see the [0.2.14 preview 1 guide](https://github.com/ManoloRemiddi/augmentor-agent/blob/v0.2.14-preview.1/docs/WINDOWS-PREVIEW.md).

New profiles use DSH. Saved Pi selections are retained. Handy provides dictation and the
agent replies in text. Users with an existing DSH profile can keep using DSH.
**Do not install this candidate over another version.** Use a clean Windows
account for testing until a migration procedure is qualified.

### Existing DSH profiles and WinError 448

Earlier builds used directory junctions for managed DSH. Windows can
block those links with WinError 448. New managed profiles in this candidate
use ordinary directories and DSH’s own module proxies. Existing installations
keep their original layout. There is no automatic conversion.

If you see a layout error, keep Windows protections enabled and preserve your
profile. Use its matching app version or **Use existing DSH** for a compatible
running service. For [issue 58](https://github.com/ManoloRemiddi/augmentor-agent/issues/58)
include the Windows build and Augmentor version. Omit credentials and
private configuration.

### System requirements

Windows 11 **25H2 or later**, build 26200 or later.
Choose **x64** for Intel/AMD PCs or **ARM64** for Windows on ARM.
Find your processor type in Settings → System → About → System type.
Windows 10 and Windows 11 24H2 are not supported by this installer.
RTX Spark hardware has not been tested; ARM64 compatibility is not hardware certification.

## Before downloading

This preview is **unsigned**. Windows may warn about an unknown publisher or block
it under Smart App Control or your organisation's security policy. Only download
from [augmentoragent.com](https://augmentoragent.com/#windows-download) or the
[official release](https://github.com/ManoloRemiddi/augmentor-agent/releases).
If SmartScreen offers **More info → Run anyway**, proceeding is your decision after
checking the source and checksum. If Windows policy blocks it, wait for a signed
release. Do not turn off Defender, Smart App Control or organisational protections.

## Install and connect

1. Download the installer matching your System type and open it. Install as your
   normal Windows user. Python, Node, PowerShell, Pi, DSH and required plugins are
   bundled; no separate developer tools or system runtime installation is needed.
2. Leave **Open Augmentor** selected when installation finishes. Afterwards open
   **Augmentor Agent** from the Start menu. There is one installed application.
   Login startup is optional in the installer.
3. In **Agent setup**, start DSH and open its browser interface to choose a
   model. For a local server, use its actual endpoint and model ID. Check that
   the server is running. Model weights and provider access are separate.
   Existing Pi users can still use **Connect a model** in Settings.
4. Send a short message and confirm you receive an answer. Close and reopen the
   desktop to check that your conversation is preserved.
5. To add Browser, choose **Browser setup** and select the installed Chromium-based
   browser you want to use. You can browse to its `.exe`; it is not restricted to
   a fixed brand list. Setup opens its extension page and supplies the extension
   folder. Enable **Developer mode**, choose **Load unpacked**, select that folder
   (paste the supplied path), and pin the extension. Use the matching bundled
   extension, not an older separately downloaded copy. Browser stores and enterprise
   restrictions may limit developer-mode extensions. Comet on Windows has not been
   physically qualified.
6. Press **Ctrl + Alt + Space** to show or hide Augmentor. The default second-window
   shortcut is **Ctrl + Alt + Shift + Space**. Change shortcuts in settings if
   another application uses them. Appearance → App size adjusts the entire UI.

## Dictate into other applications

Desktop checks for a local model on first launch. If needed, review the linked
model terms and choose **Download and enable**. A saved off setting stays off.
Open **System dictation** in Settings. Click the test field, hold the displayed
shortcut (normally **Ctrl + Space**) while speaking and release it. Check the
words and repeat in a normal editor. Allow desktop microphone access in Windows
Privacy & security if needed. You can change the microphone, shortcut, activation
mode or turn dictation off here. Escape or **×** cancels a recording.

The recording pill uses Augmentor's colours and animated circle. No separate
Handy installation or Handy tray is needed. Physical microphone and typing into
other Windows applications still need acceptance on your machine. Administrator
applications may restrict input from an ordinary-user application.

## Preview limits and updates

Click the version in Settings to [check for updates and download a verified installer](PREVIEW-UPDATES.md). Unattended installation and in-place cross-version replacement remain unavailable. For a different preview version, back up your data and follow the removal instructions below before running the new installer. To repair
this exact build, first finish active tasks, turn off System dictation in Settings,
and close all Augmentor windows/browser work, then use Installed apps → Augmentor Agent → Modify or rerun this same installer.
Do not delete conversations or settings to bypass a refused repair.

Local memory engine provisioning, desktop automation and Codex integration
remain unqualified on Windows. Handy dictation is bundled. Physical transcription
acceptance is separate from the automated lifecycle checks. The source contains
other shared controls and adapters whose presence does not establish readiness.
No account from the developer's machines is included.

## Remove or report a problem

Use Settings → Apps → Installed apps → Augmentor Agent → Uninstall. Finish active
work, turn off System dictation in Settings, and close Augmentor first. App removal retains conversations and settings.
Personal data is stored under `%LOCALAPPDATA%\Augmentor`; installed program files
are under `%LOCALAPPDATA%\Programs\Augmentor Agent`. Do not manually remove data
unless you intend to erase it. Repair/recovery copies also consume disk space.

When reporting feedback, include x64/ARM64, Windows version/build, whether setup or
first launch failed, the exact visible message and browser name. Share a screenshot
if useful. Keep API keys and private conversations out of public issues. You can
[open an issue](https://github.com/ManoloRemiddi/augmentor-agent/issues) or send feedback
to the person who provided this preview.

## For maintainers

Preview 1 of 0.2.14 uses `release/windows/public-preview-0.2.14.json`. The 0.2.19
candidate uses DSH for new profiles and preserves existing DSH selections.
It accepts Handy dictation and replies in text. Installer uploads require an
explicit manual run with upload enabled after qualification.

Build from one committed shared revision with **Windows public preview build**.
Both architectures use hash-locked private runtimes and the explicit profile in
`release/windows/public-preview-0.2.19.json`. Staging compiles launchers without development
qualification switches, seals all files, and the build verifies native public
launcher rendering and the complete inventory before packaging. Inno compiles
normal per-user Known Folder paths and refuses disposable qualification locations
in public mode. Publish installers, SHA256SUMS and this guide together. Unsigned
public preview is distinct from future signed/stable delivery. Hosted rendering is
not a physical acceptance test; x64's hosted Server runner does not install this
25H2-only public Setup.

### Migration rehearsal on December 16

In a disposable standard Windows x64 account, the development build at
`39e69c59` (0.2.13) was uninstalled before installing the public 0.2.14 preview
at `8dabb243`. The same procedure restored the exact prior installer. All
514 monitored settings and data entries matched at each transition. The
bundled managed DSH integration reopened the same conversation and added
a deterministic reply on each build, including after rollback. Both installed
Desktop executables rendered a preview.

This covers a synthetic managed DSH profile with a loopback model. It does
not qualify overlay installation, a separate development Harness, all 0.2.13
distributions, startup registration, or reboot. Keep the clean-profile guidance
above for public installations.

### Existing profile check on December 16

On one Windows 11 x64 system, a private 0.2.13 deployment was replaced
with preview 1 after closing the applications, restoring a backup to a
separate directory and checking the original installer. The uninstaller
left one Python bytecode file under `current/python/Lib/__pycache__`.
Setup refused the unidentified directory. A maintainer inspected and
archived the remaining directory before retrying. If you see this error,
keep the directory and ask for recovery assistance. Do not remove the
application or data trees to force setup.

Before first launch, only the installer selection changed among the
previously recorded files and links. After a Windows restart, both the
installed Desktop and a separately configured Harness continued their
own local-model conversations. Existing archives and preferences were
checked against the backup. This was a supervised transition on one
specific system. The separate Harness was preserved, not installed by
Setup. The public clean-profile guidance still applies.

The installed application proof now checks that removal leaves no
`current` directory, including empty folders and generated Python caches.
