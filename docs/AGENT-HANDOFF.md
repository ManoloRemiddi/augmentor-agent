<!-- Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0 -->

## Handy first launch · development only · 20 December 2026

Source `99f9d137` adds [desktop setup checks](HANDY-INTEGRATION.md#desktop-setup-checks-development-branch).
On Linux 101 targeted tests passed and one Windows-only case skipped.
Isolated desktop trials covered declining download, cached activation and
virtual-microphone insertion into a second application. On two Macs the
revised settings form loaded offscreen against running brokers in read-only
mode. The shortcut check identified a prior macOS conflict and a separate
window binding. Physical Mac input was verified on earlier installed software.
Retest the packaged changes on all targets, including Windows and physical
Mac upgrade with stable signing, before publication.

## 0.2.18 preview · 18 December 2026

See [versions and verified downloads](PREVIEW-UPDATES.md) for Desktop and
Browser. Users of earlier versions need one manual upgrade. The app never
runs a downloaded installer automatically. New Mac profiles use Control +
Shift + Space for Handy. Check the saved shortcut in dictation settings.

[PR 70](https://github.com/ManoloRemiddi/augmentor-agent/pull/70) passed
33 checks at `d8b71e78`. The [Debian, Browser and Mac packages](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/50293044694)
and [Windows installers](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/50293049129)
came from that revision. Clean Windows installation and the 0.2.17 upgrade
and rollback used separate test accounts on Windows 11 x64. The hosted
ARM64 installer passed the same version sequence. The hosted x64 installer
check verified rejection of an older OS. The Debian package checks exercised
older migration baselines. On Apple silicon an isolated copy upgraded from
0.2.17, rolled back and upgraded again. Local DSH restored the conversation
and Handy transcribed synthetic speech. These checks do not qualify live
microphone insertion, Gatekeeper approval or unattended installation.

## 0.2.17 preview qualification (historical)

New bundled Linux and Windows profiles use DSH. Existing choices take priority.
See [upgrade checks](DESKTOP-DEPLOYMENTS.md#linux-package-and-client-checks)
and the [Windows preview procedure](WINDOWS-PREVIEW.md). Earlier records below
describe earlier builds.


## Windows first connection, 16 December 2026

Do not distribute 82266ca3. Its sealed installer passed the health render and
started Pi, but Save rejected the inherited permissions of the temporary
model validation directory. The replacement creates a protected, exclusive
directory before writing any provider data. Run
`node --test tests/model-private-save.test.mjs` with the bundled interpreter
and sealed payload. A standard Windows 11 account reproduced the refusal, then
passed validation, save, deterministic local chat and reopen without replay
on an isolated copy with this change. Repeat with the next complete installer.
Keep the hosted memory deadline investigation separate.

## Windows memory timing, 16 December 2026

The Pi owner keeps up to two idle Python relays for memory. Each request still
opens a new authenticated named pipe. Aborts discard the helper and only
an explicit pre-delivery missing endpoint permits startup and retry. The
existing Stop, capture and activity deadlines are unchanged. Other clients
keep the previous transport. Run the private memory timing fixture through
`tests/windows-memory-activity.test.mjs` and the command and plan suites.
On a physical Windows 11 isolated copy, ten concurrent test rounds passed,
including 200 activity owners. A separate cancellation check rejected the
aborted call and returned the next session identity correctly. This does
not establish hosted or packaged acceptance. Keep public assets withheld
until fresh native installation, memory, privacy and cross-platform checks pass.

## Debian qualification follow-up

Exercise the packaged host without an Office environment override. Check the
[Debian preview policy](HARNESS-OFFICE-PREVIEWS.md) and run artifact review,
clean installation and lifecycle proofs before distribution. A successful
source checkout test alone does not establish installed behavior.

## Cross-platform qualification, 16 December 2026

Local integration based on 47194049 combines the Harness draft and main. Keep
installers out of public releases until qualification finishes. Linux exercised
sealed cold launch, occupied ports, crash recovery, stable restart and forced
origin changes in disposable profiles. Browser checks cover fresh AH selection
and preservation of older DSH profiles. Two builds with different temporary
directories produced 158 identical web files. Real Chromium opened the patched
spreadsheet parser and Metafolder UI.

Both client adapters attached to the existing Mac LaunchAgent for a read-only
protocol check. Eleven isolated adapter cases passed there. Windows x64 verified
both clients against a running isolated Pi owner, two local model replies and
ten registration and packaging tests. Windows development staging now declares supervised AH
startup. The x64 disposable copy passed concurrent Desktop and Browser
startup, unsent-draft refusal, clean maintenance and repeat startup.
Seventeen Windows registration and supervisor checks passed. The real Qt
window returned five correct replies with a local model. All packaged builds
still need installation and upgrade checks. See [client scope](AH-DESKTOP-BROWSER.md).

A second Windows run with a saved speech preference returned five correct
text replies. Verify visibility before the first controls update. The packaged
Handy broker passed its shortcut and lifecycle proof without microphone input.
The deployment and packaging scripts now require both session prompts and
product metadata. Keep config/agent-persona.md and config/browser-recovery.md
in the staged application even when assembling a local test copy.

At 7bb25484 the Linux Node suite passed 2212 with 39 skips and the
native suite passed 1350 with 48 skips. Two traced Pi privacy tests connected
only over loopback. The Mac passed 74 focused Qt tests. Windows used a
disposable application copy with bundled runtimes. Qualify actual installers,
upgrades, reboot recovery and packaged network behavior separately. Managed
DSH setup under Windows RedirectionGuard still has issue #58.

Hosted Windows x64 and ARM64 at d749bd19 exposed an outdated service
expectation. Prompts and memory must start without launching AH. The Windows
notice inventory now includes the pinned sharp and LibreOfficeKit inputs.
The two hosted Mac versions also caught live DSH frames without timestamps.
The repaired reader preserved the reply through an actual Mac Qt approval,
question, fork and continuation in an isolated development bundle. Test both
hosted architectures again before drawing package conclusions.

The Unix package change after 06655f27 passed isolated fresh default setup,
a deterministic provider check, file writing, model restore without replay,
concurrent client startup, draft refusal and a cold restart on a staged Linux
tree and a Mac ARM64 development bundle. The local Mac build used the pinned
Node and system npm 10 with a native sharp round trip after excluding the
redundant optional Wasm image engine. Hosted equivalents remain required.
Windows staging removes npm's checked private GUI alias before moving the
dependency directory. All other redirects remain subject to the payload seal.
The legacy managed DSH profile junction is separate.

## Pi browser resubscription

The earlier lost-watch report below now has a focused repair. The Windows x64
source preview restored the conversation in the existing tab after an idle
owner restart, with no refresh or repeated send. A draft correctly blocked an
earlier shutdown attempt. Eight controller and server checks passed on Windows
and Linux, plus three reconnect checks on Apple silicon. The isolated Windows
preview needed the seven shared prompt assets from apps/browser/extension for
the transport checks. Include them in packaging. No installer is qualified by
this result.

## Pi Windows record performance

The owner now reuses a single isolated Windows helper for private records. See
[Harness timings and safeguards](AUGMENTOR-HARNESS.md#windows-record-latency).
Windows x64 exercised the compiled source in an isolated profile and a returning
browser session. Refreshing that tab was necessary after owner restart. Investigate
automatic resubscription separately. This remains a source preview on the Harness
branch. Public Desktop binaries and their DSH backend are unchanged.

## Windows Harness launcher, 15 December 2026

The original open-harness command returned ENOENT on a live Windows x64 Pi session. The launcher now uses the shared owner transport, including the authenticated Windows relay. The new launcher test passed on Windows and Linux. A physical Windows browser session opened and answered a local model prompt after a host restart. This was an isolated source preview with a separately started memory service. It does not qualify a Windows Pi installer or replace the public Desktop backend.

[October 21 telemetry safeguards](TELEMETRY-AUDIT-2026-10-21.md): the running Linux
memory container now disables Hugging Face/OTel reporting and loads cached models
offline, retaining its image/data/model/resource contract and stopped rollback.
Actual startup/recall trace stays local. Playwright's full Chrome made unsolicited
Google requests; matching installed Headless Shell passes local MCP qualification
and is applied through the managed profile to ten loaded owners and legacy DSH.
The still-enabled legacy community updater had an independent daily tracker and
is now disabled; its UI is consequently absent. DSH restarted idle and remains
online with saved sessions retained. Blender synthetic and idle speech/MCP checks
show no external destinations. The separate preview memory endpoint was already
unavailable and was not migrated. No application seal, model placement or other
OS installation changed. Private inspect/config/traces remain unpublished.

[Browser current-chat permissions](BROWSER-CHAT-PERMISSIONS.md) now show/change the open AH/Pi chat from More → Approval mode, with future defaults separate and full access confirmed. Single-document approval claims also cover AH/Pi, preventing duplicate prompts across panels. Source **31 regressions** and actual AH/Pi Chromium actions pass; compatible and exact sealed MX checks plus the actual installed code-folder/native-host action test pass on isolated synthetic data. MX client is selected and its unpacked extension files updated; **the owner must reload the already loaded extension once**. No owner permission/default, chat/history, runtime or speech changes. Small rollback retained; managed scratch removed, immutable unchanged files share storage. Mac source is common; installed Mac rollout is not claimed.

[Effort picker labels are installed on MX, Air and Mini](HARNESS-CONFIGURED-MODELS.md#installed-on-mx-air-and-mini--october-20):
the adaptation passed `label` where the original DSH UI requires `name`, rendering
blank effort rows. Red Chromium reproduction and **20 passing checks** cover
visible options, actual Manual/high save, reload/checkmark, Off restoration and
no inference from settings, plus the existing picker and Adaptive policy checks.
Source **63004ee6** is backported to four registered packages; current MX and both
Mac owners run it, while the older MX review stays inactive. Each exact package
passes the rendered picker test; all three running owners pass served-bundle hash,
actual labels and reload checks without prompts or changed reasoning preferences.
Config hashes/history prefixes and unchanged runtime/dependency files verify.
Managed scratch and Mac temporary app copies removed; rollback retained. Reload
open Harness tabs. Off is not Auto; no Adaptive mappings were added. Air Desktop
reopened online. After the owner confirmed the MX draft was saved and the window
closed, its remaining tray process was restarted. MX Agent Desktop now verifies
online/model-ready without connection or session-restoration errors; its selected
application package is unchanged.
[Installed record](../release/harness-effort-picker-installed-20261020.json).

[Agent Desktop is installed on the personal MacBook Air](MACBOOK-AIR-AGENT-INSTALLATION.md):
**dc87d48e / 7b7c1bb0…11cab2**, AH default, actual native Send/reply and normal
reopen/restoration pass. The newer private shell-launch environment is supported
without shell evaluation. Exact sealed 27 Python/five Node and strict signatures
pass; existing research/Wiki AH, histories/model/link are preserved. Temporary
builds and superseded offline bundle removed. Comet's extension is now loaded
and pinned through its actual UI after assistive access became available. The
visible **Desktop → Augmentor Browser Extension** folder is its live source;
retain it and explicitly update/reload that copy on later upgrades. Its 67 files
match the installed signed app. Actual sidebar Send returns **AH BROWSER READY**;
Settings confirms AH Connected, and hide/toolbar reopen restores the reply and
usable composer. No browser restart/reboot or screenshot acceptance is claimed.
Current work is pushed; 38 older dirty files are saved
separately on archive/local-application-work-20261020, preserving the checkout.


[Settings trap and AH default are fixed on installed MX](AH-DESKTOP-BROWSER.md#settings-navigation-and-selected-browser-opening--october-20-follow-up):
**724bc94d** compatible client / **bd7a2cb2…cd357e7** is selected/running online.
Actual primary Home → Back and Settings reopening pass with physical clicks;
real local-Qwen reply/restoration and selected AH browser-page issuance pass.
More now says **Open harness in browser**; AH is the new-selection default,
DSH remains selectable. Candidate 25 Python/four Node and common 12/34 regressions
pass. One sealed release and one labelled verification chat; scratch removed,
projects/history/Handy/rollback/live Mobile preserved. Custom Browser default is
updated/tested but its loaded extension still needs one reload. This supersedes
the prior surface adoption's default/navigation behavior.


[Selectable AH backend in Desktop and Browser](AH-DESKTOP-BROWSER.md) adds an
explicit installed-Harness connection alongside DSH and legacy Pi, with separate
conversation keys and no empty-profile fallback. Compatible MX Desktop is
selected/running on **0bae0f1b**; actual AH metadata and synthetic SDK/Qt replies
pass. The custom Browser folder is updated; its loaded extension needs one reload
if already open. DSH, Handy, histories and rollback are preserved.

[Personal Mac Harness installations](HARNESS-MACOS-INSTALLATION.md): the Air and
Mini run the existing **38fabc4d / 7e16b745…c9a299** macOS artifact from PR #51.
Air inventory 6,122 files and focused 17/17; real DeepSeek/GX10/Olares replies
and default AH READY verified. Both actual launchd recoveries preserve browser
link/model/history; OpenAI sign-ins cancelled/reconciled at owner's deferral.
Air AC-only awake LaunchAgent retains battery/display sleep. No MX build/copy,
Linux activation, new physical reboot or Wiki macOS qualification. This is an
installed deployment record, not an implementation merge or new release seal.

[Harness reboot startup](HARNESS-BROWSER-OPENING.md#login-startup-and-recovery--october-20)
is installed: controller **c48d647c / 97e77042…6b7d86c**, normal **Augmentor Harness**
menu/`augmentor-harness`, enabled graphical user service plus XDG login action.
Actual supervisor crash auto-recovers while the same owner stays online; normal
browser launch and a fresh bare-address IAB tab pass. **111 chats / Metafolder29**,
registry24, private identity/config and app **6fa33389…5d265e0** stay unchanged.
Source **32 Python / six exact-seal SDK cases** cover cold startup, concurrent
opens, runtime crash, controller recovery, maintenance and port collision. Zero
owner generation/new full app copies/seals. The old fix persisted identity but
missed login server startup; the real reboot gap is reproduced and restored.
A second physical reboot with this setup is not performed. Wider coupled
consolidation, voice and other OS startup adapters remain separate.
[Evidence](../release/harness-startup-20261020.json).

[Harness Improve prompt](PROMPT-IMPROVEMENT.md#harness-input-box--october-19)
is installed inside the input at the upper right on **c0c7b6d9 /
6fa33389…5d265e0**. Source 28 Node/four Native; ordinary/sealed each 32 Node/nine
Python; exact registered SDK six. Actual local-Qwen unchanged/rewrite/Undo and
fresh bare-tab opening pass, zero chat submissions; test draft cleared. Registry
23→24 preserves the current 110 conversations and Metafolder revision 26;
4,791 cold-backup files verify, explicit empty-queue/export/MCP housekeeping
checked. One seal, scratch removed, prior pilot rollback kept; main/production
unchanged. Hosted new Linux SDK pending, Mac failed, Windows pending at this
snapshot; later OS/voice/full coupled consolidation remain separate.
[Evidence](../release/harness-improve-prompt-20261019.json).

[Registered DSH projects are now imported and grouped](HARNESS-PROJECTS-MIGRATED-2026-10-19.md):
**29 workspaces / nine Metafolders / 106 source conversations represented** in the
actual pilot, 105 newly added and the earlier import/continuation preserved.
VR-RasterStudio stays in DSH as requested. The already-shipped MIT plugin is
now enabled. Source/cold-profile backups and all installed archive checks pass;
actual UI verifies group reassignment, imported-chat opening and fresh-tab
persistence. No original data removed, owner inference or new app build.
This supersedes the earlier pilot-only transfer gate; production consolidation
and later platforms remain separate. [Evidence](../release/harness-projects-metafolders-migration-20261019.json).

[Pilot browser opening is now installed and verified](HARNESS-BROWSER-OPENING.md#installed-pilot--october-19).
The existing pilot keeps its fixed address, credential, three conversations,
settings and shared pair on qualified artifact **2a3b1c41…1b4c89**. Actual CUA
checks show Connected and an available composer in new plain-address tabs, on
reload and after an actual pilot restart. **363 backup files** verify; all 21
original protected prefixes and shared rows remain. Registry **22→23** changes
only the pilot deployment; main/production selections stay old. Default Chromium
was opened through the owned launcher; its UI was not directly inspected. No new
app build, owner inference or project transfer. The larger cold migration remains
separate; prior registry 22 plans are stale. [Evidence](../release/harness-pilot-browser-opening-installed-20261019.json).

[The browser-opening replacement is qualified](HARNESS-BROWSER-OPENING.md#exact-replacement-package-and-remaining-switch--october-18):
application **576975c0**, artifact **2a3b1c41…1b4c89**, **434 Python / 88 Node**
in each ordinary/sealed tree, declared-runtime core **233**, six exact sealed
SDK reopen cases and nine retained roles in place. The old preview and idle Host
are closed with explicit owner approval; saved data remain. Registrar **20→22**
pins existing main/pilot origins and registers normal Applications entries while
keeping both current owners. **Selected/running apps are still old.** Chromium
exit, fresh full cold backup, coupled switch, loaded Browser/host and owner pilot
continuation remain. One new package; no owner migration or inference. This
supersedes the earlier draft blocker and 4f83 pending supplier below.
[Evidence](../release/harness-browser-opening-qualification-20261018.json).

[Independent browser opening](HARNESS-BROWSER-OPENING.md) now remembers a verified
operator login and the profile's private local address across tabs/browser/Host
restarts; inspectors stay scoped. **22 Node** pass with original Chromium GUI and
native relocation, zero provider requests; TypeScript/GUI build pass. Source only:
one new immutable candidate and the backed-up swap remain. The owner explicitly
authorized closing the old preview and DSH, resolving the prior draft blocker.

[Final independent MX prerequisites](HARNESS-BROWSER-CODE-PUBLICATION.md#protected-parent-and-full-linux-results--october-18)
are complete: Browser parent protected with original mode retained and code
unchanged; full Linux SDK **39079128742 / 39079523341** succeed. No new app copy
or owner migration. The older preview still has an unsent draft and refuses
shutdown; owner save/finish/close and Chromium coordination are required before
the cold cut. Keep all clients/data intact while waiting.

[Current MX cut preparation](HARNESS-BROWSER-CODE-PUBLICATION.md#current-owner-readiness--october-18)
verifies the 48-input stage and 32 prospective startup/registration images; only
the registry content changes (20→21). Ordinary Native/reviews and DSH/workspace
jobs are idle, but the older `harness-preview` has an unsent draft and refuses
shutdown. Preserve it and wait for owner save/close; Chromium coordination remains.
Linux hosted publication/recovery passes; full Linux job is still running at the
recorded snapshot. No owner mutation or app copy. [Record](../release/harness-mx-current-cut-preparation-20261018.json).

[Browser code publication](HARNESS-BROWSER-CODE-PUBLICATION.md) now binds the small
extension code folder to client transaction **schema 4**, with exact atomic reverse
and forward-only finalization. **167 Python** pass, including 23 Browser cases and
real process deaths; actual old/incoming code checks are read-only. Controller-only:
reuse sealed application **4f83b7e8**, no new app copy/release or owner cutover.
Current apps, registry 20, 36 protected files, stores/settings and services verify
unchanged. Chromium coordination, safe quiescence, one fresh three-pair cold cut
and ordinary/owner continuation remain. [Record](../release/harness-browser-code-publication-20261018.json).

[Installed MX launch guards](HARNESS-CLIENT-PUBLICATION.md#installed-mx-launch-guards--october-18)
now cover Native/Home/mobile/Browser helpers, preview and review opening, embedding
and future DSH/one existing workspace service starts. **29 startup files / two
preview files**, registry **20**, original entries/menus preserved. Six actual
legacy compatibility and nine installed-command fence probes pass on authored
isolated profiles. No app/service restart, build selection, migration, owner
model call, full app copy or new release. Native/review PIDs, 36 protected files,
shared rows/settings, selections and GPU/voice services verify unchanged.
The current **28-root / three-pair** map passes live metadata bounds (~7.59 GiB);
it is not a cold snapshot. Couple the Browser code-folder update/recovery to
publication before the real cut; coordinate Chromium, quiesce all callers, capture
once and verify ordinary continuation. [Record](../release/harness-bootstrap-preadoption-20261018.json).


[Combined immutable MX qualification](HARNESS-CLIENT-PUBLICATION.md#combined-immutable-mx-qualification--october-18)
now passes **411 Python / 66 Node in each ordinary and sealed tree**, plus **210
core cases with the declared runtime**, six exact sealed SDK reopening cases and
retained-role/Prompt Library/Improve checks. Source **4f83b7e8**, private unselected
**20261018-003235-2d294c67**, artifact **535ad8e6…7b4f1be**, **24,805 inputs / 1,143
compiled files**. Linux SDK **39075248056 succeeds**; Mac fails an authored initial
memory-status assertion and Windows is pending at the snapshot; no whole-matrix
pass. One superseded candidate removed: **79 copies / ~43.06 GiB recovered**, about
**101 GiB free**, scratch empty and two latest extra candidates retained. Owner
apps, 36 protected files, shared data, registry18 and services verify unchanged.
No owner cutover or migration; exact bootstrap/loaded Browser/fresh cold cut and
owner continuation remain. [Record](../release/harness-combined-client-package-20261018.json).


[Registered reviews and complete managed launch entrypoints](HARNESS-CLIENT-PUBLICATION.md#registered-reviews-and-complete-launch-entrypoints--october-18)
now bind selected reviews to the same verified artifact/common store with exact
registry/opener reverse and crash recovery. Home reads selection under the gate;
explicit legacy Browser/mobile alias adoption retains arguments, environment and
selected Node PATH, and carries reviewed before-hashes into preparation.
Publication schema **3**, local **144 Python / 18 Node** pass (authored isolated
profiles; synthetic health replies). No full app copy, owner migration or installed
change. Actual bootstrap pre-adoption, one combined immutable qualification,
matching loaded Browser and the fresh three-pair owner cut remain.
[Record](../release/harness-launcher-publication-20261018.json).


[Shared-data adoption into the existing canonical store](HARNESS-SHARED-DATA-ADOPTION.md)
now binds multiple full/explicitly partial sources to client publication schema 2,
with cold archive schema 2. Local **121 Python / 144 Node** pass: 21 real SQLite
adoption cases, multi-source/partial-source recovery, exact component reverse and
post-reopen work preservation. No full app copy, owner migration or installed
change. A read-only advisory audit identifies a third legacy Native shared pair
containing only automatic memory; include it in the real cold graph. Actual
combined-artifact/bootstrap/Browser qualification and owner continuation remain.
[Record](../release/harness-shared-data-adoption-20261017.json).

[Protected preview shared binding](HARNESS-CLIENT-PUBLICATION.md) now preserves existing preview config/state/socket/provider paths while applying only an explicit shared pair. Native/Browser/status startup refuses pending maintenance; protected helpers are required. Reviewed Home helper publication reverses exactly. Local **51 Python** pass (seven new preview / 23 publication cases); no full app copy, installed change or owner data migration. The original 75-copy cleanup plus three verified duplicates now totals **78 copies / 42.51 GiB recovered**, with about **100 GiB free**. Ambiguous old output/profile trees remain. Qualify one combined artifact and bind shared-data adoption before the real cold cut.

[Cold-backed matching client publication](HARNESS-CLIENT-PUBLICATION.md) now links
configuration schema 3, reviewed bootstrap images and both build selectors. Exact
pre-finalization reverse and interrupted forward finalization are covered; linked
configuration cannot be changed through its configuration-only API. Local **92
Python / 10 Node** pass, including real SDK warm/cold review reopening. One temporary
assembly was removed; no owner archive, activation or new retained release. Exact
bootstrap pre-adoption and one combined immutable qualification remain. Full Linux
SDK **39067753095 succeeds** at **eca4c7fa**, including all 22 publication cases.
[Record](../release/harness-client-publication-20261017.json). Bind the approved
shared-data merge/target receipt and fix the legacy preview selector comparison
before any real store switch; owner activation remains unperformed.

[Existing Native provider retention](HARNESS-NATIVE-SETTINGS.md#retain-the-existing-provider-during-the-client-update--october-17)
restores verified public provider/session/settings code while retaining newer Pi
cancellation, request identity and maintenance guards. **201 focused Python** pass,
including a repeat with locked transport 1.8.0. Synthetic/offscreen only; no owner
service, setting or installed change, no app copy. Actual cold activation,
matching clients and owner continuation remain; voice expansion stays deferred.
Linux SDK **39065133516 succeeds** at runtime **2c7bb68b**, including all 201 Native
cases. [Qualification record](../release/harness-native-provider-retention-20261017.json).

[Retained Native/Browser progress and cold-cut planning](HARNESS-NATIVE-SETTINGS.md#retained-progress-thinking-and-current-cold-cut-map--october-17)
restores verified public request stages, saved thinking and late-callback guards.
Local **161 Python / 24 Node / 130 Browser** pass; no owner change or app copy.
Named-file archive roots cover both deployment selectors without duplicating
program releases. Current 21-root/two-pair sizing is advisory only; matching
client/bootstrap adoption, cold capture and finalization/reverse remain. Hosted
Linux SDK **39063815081 succeeds** at workflow **222ae6e9** / runtime **889ad6cb**.
[Qualification record](../release/harness-progress-cut-map-20261017.json). Preserve
the currently configured Native provider before any matching client activation;
voice expansion remains deferred.

[Recovered existing Native settings](HARNESS-NATIVE-SETTINGS.md) restores the inline
public interface and named-agent/model retention before shared-backend adoption.
Local **137 Python / 20 Node**, type checks and actual preview light/dark visual
inspection pass. Public historical body/recipe provenance is recorded; private
baseline source is not copied. Current Handy/Quit/appearance/Pi inspector and
maintenance/dirty-draft controls are preserved. No installed change, full app copy
or new artifact. Matching activation/finalization/reverse and owner continuation
remain. Hosted Linux SDK **39060753072 succeeds** at runtime **c1475178**, including
the 109-case Native group. [Qualification record](../release/harness-native-settings-20261017.json).

[Cold data archive and current-cut binding](HARNESS-DSH-INSTALLATION.md#cold-data-archive-and-current-cut-binding--october-17)
adds **a0f1f16d**. Source **143 Python / four Node** pass, including ten archive cases.
Real public-profile archive/offline restore and backend/Native-adapter checks pass
on authored data with the real 64 GiB reserve. Explicit coverage avoids whole mixed
app roots; old backups do not become current automatically. No owner snapshot,
installed change or app copy. Real caller/root map and matching activation/reverse
remain. Linux SDK **39057936198 succeeds** at c3a6adae / runtime a0f1f16d.
[Record](../release/harness-cold-backup-20261017.json).

[Managed-client maintenance fence](HARNESS-DSH-INSTALLATION.md#managed-client-maintenance-fence--october-17)
adds **e58a72b9**, transaction v2 and deployment/profile markers. Source **133 Python /
four Node** pass; 11 actual managed launcher paths and interrupted marker recovery
are tested. Ordinary selection shares readers but refuses pending maintenance;
normal startup installation is fenced too. Real backend/Native-adapter preflight
and owner preservation pass again. No installed change/new app copy. Full backups,
real caller adoption and matching selection/finalization/reverse remain. Linux SDK
**39055975304 succeeds** at beaa1b2f / runtime e58a72b9.
[Record](../release/harness-dsh-managed-fence-20261017.json).

[Controlled backend and actual Native-adapter preflight](HARNESS-DSH-INSTALLATION.md#controlled-replacement-backend-and-native-adapter-preflight--october-17)
adds 517b71db and portable-Python follow-up **39a717c1**. Final source **126 Python /
four Node** pass, including nine backend cases. Real DSH/product 0.2.13 and the
actual sealed candidate adapter match on authored isolated data; namespace cleanup,
CLI/launch bindings, stale endpoint and exact config reversal pass. Successful
checks retain the startup fence. Owner staging binds 48 inputs/10 edits, keeps
20 paths. No installed change/new app copy. Full backups, real graph/all-client
adoption and selection/finalization/reverse remain. Linux SDK **39054592182 succeeds** at 39a717c1;
prior failures and the CI-only AppArmor/libc corrections are recorded in the guide.
[Record](../release/harness-dsh-backend-preflight-20261017.json).

[Cold configuration journal and profile gate](HARNESS-DSH-INSTALLATION.md#cold-configuration-journal-and-managed-startup-fence--october-17)
adds b78996eb: source 117 Python/four Node pass; exact SDK discovery 27 overlaps.
Real upstream DSH retains/releases its profile reader and refuses a pending fence
on an authored isolated profile. Apply/reverse survive per-file process death;
completed config remains fenced pending client orchestration. No installed apply
command, owner change or new app copy. Full backups, client selection/finalization
and real owner acceptance remain. Linux SDK 39049376766 is a terminal success, including the changed
preservation/profile-gate steps.
[Record](../release/harness-dsh-configuration-transaction-20261017.json).

[Immutable preservation candidate](HARNESS-DSH-INSTALLATION.md#immutable-preserved-integration-candidate--october-17)
qualifies 73675d62 / 20261017-180443-c8315564 (a4dc0eb2…6ef93): ordinary/sealed
42 Node/90 Python, recorded Python repeats 90, plus 11 sealed Office/inspection
cases. Actual retained-role cold replies/shared prompts pass against sealed code;
actual configuration stages read-only with 46 inputs/10 edits. Linux SDK
39047120454 succeeds. One scratch app removed and the superseded unreferenced
candidate retired; owner main/pilot and data unchanged. Cold-backed-up integration
activation/reverse, matching clients and real owner acceptance remain.
[Record](../release/harness-dsh-preserved-package-20261017.json).

[Retained role and library qualification](HARNESS-DSH-INSTALLATION.md#retained-roles-cold-ownership-and-prompt-library-bridge--october-17)
adds e07e5db6: source Python 90 pass. Actual retained personal modules run in place
inside a read-only filesystem/isolated-network fixture. Cold saved-role replies,
current memory ownership, identity, shared instructions/templates and non-submitting
draft improvement pass with three controlled local model calls. The stage keeps
the frontend, replaces its limited backend, and rebinds identical public entries:
46 inputs/10 module changes; 20 remaining literal paths stay protected. Actual
owner app/data remain unchanged; immutable cold activation/reverse and full real
owner acceptance remain. Prior Linux SDK 39043965407 succeeds; new code CI pending.
[Record](../release/harness-dsh-retained-graph-20261017.json).

[Custom DSH preservation stage](HARNESS-DSH-INSTALLATION.md#preserved-custom-integration-stage--october-17)
adds source-only private staging/verification at 3777cc92. Python 85 pass. Actual
profile staging binds 28 inputs, keeps peer edits and proposes two module changes;
21 retained module paths still need graph qualification. No owner execution/write
or activation, no full app copy. Immutable incoming/cold backup/matching-client
transaction and reverse acceptance remain. [Record](../release/harness-dsh-preservation-20261017.json).

Terminal CI: prior Linux SDK 39042645605 succeeds. Full validations 39041187997
and 39041724378 pass application checks then refuse the existing public Office
source/rebuild packaging gate. Earlier live observations below are historical;
no whole-workflow/package or later-platform approval is claimed.

[Linux DSH 0.2 installer qualification](HARNESS-DSH-INSTALLATION.md) adds exact
family checks, declarative presets and modern workflow composition at 6a82cf82.
Source Python 73 pass; exact SDK setup command 18 overlapping cases pass. Actual
upstream 0.2 install/restart/both roles/selected shared library/cold histories pass
on authored data, with only the upstream zero-depth header default. All three
traced trees make zero INET connects; no owner model/profile/service change.
Actual edited owner composition/metadata still requires deliberate preservation;
normal automatic replacement remains refused. No new sealed application copy.

[Public DSH contract correction and real managed backend](HARNESS-SHARED-PROFILES.md#public-dsh-catalogue-contract-and-actual-managed-backend--october-17)
qualifies c6653b75: truthful unknown backend identity, four current-source live read
routes and actual disposable DSH 0.2 idle-reader/release proof; Python 53/53 pass.
The public wire already supports those reads. Modern setup/install pins and
preservation of custom composition still need qualification; actual product
0.2.11/0.2.13 refusal remains. No installed owner change or extra app copy.
[Evidence](../release/harness-dsh-catalog-contract-20261017.json).

[Storage cleanup and resumed MX work](HARNESS-BUILD-STORAGE.md): 75 unused app
copies removed, 40.89 GiB recovered; root now about 99 GiB free (89% used).
Required one-workspace/64 GiB reserve workflow replaces persistent checkpoint
copies. Focused source 45 Node/91 Python and type checks pass; affected final DSH
routes pass 3 Node/12 Python again. Direct/delegated opt-in DSH launch preserves
service environment and guards idle readers; actual upstream backend/cold owner
adoption remains open. Installed main/pilot, projects, histories and needed backups
remain unchanged. [Aggregate record](../release/harness-build-storage-20261017.json).

Terminal CI update: [39036728003](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/39036728003)
(5df1282a / runtime add7b891) ends with 2,141 root passes, two failures and 53 skips;
[39035553761](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/39035553761)
(22103e61) ends with 2,143 passes, one failure and 53 skips. Both fail the changed-
source Office case; the newer run also exposes the inspector callback fixture race.
Source-boundary/Home/component jobs pass. Source corrections pass all 11 affected
cases locally; a new hosted conclusion is pending. Neither run is restarted.
The independent public Office packaging gate remains open.

[Sealed embedding follow-up](HARNESS-SHARED-PROFILES.md#sealed-embedding-follow-up-and-existing-configuration--october-17)
qualifies add7b891 / 20261017-152350-2c67edd7, artifact 112ec5c4…7dd53:
24,761 inputs/1,143 compiled; source/ordinary/sealed each 42 Node/82 Python plus 12
overlapping recorded-interpreter cases. Unselected; original reviews/owner stores/
services unchanged. The adapter-reported 0.1.5-rc.1 is synthesized, not a verified host version;
CLI on disk is 0.2.0-rc.2 and modern live API routes succeed. Product integration
0.2.11 refuses candidate 0.2.13. See the [correction and storage workflow](HARNESS-BUILD-STORAGE.md). Existing peerDependencies/composition edits require preservation
before a matching upgrade; automatic replacement is not qualified. Earlier live-CI observations below are historical; the terminal update above
supersedes them. [Record](../release/harness-shared-embed-package-20261017.json).

[Embedded shared launch and production preflight](HARNESS-SHARED-PROFILES.md#embedded-entrypoint-and-actual-production-compatibility--october-17)
adds the missing idle embedding-server reader/selected pair while retaining SDK
proxy and write restrictions. Source 42 Node/82 Python pass. Actual sealed 22103e61
preflight refuses the real 0.2.11 DSH integration (candidate 0.2.13), before catalogue;
home identity matches. No owner update/restart/export, version bypass or extra
project transfer. Matching integration/extension and normal guarded cold cutover
remain. [Record](../release/harness-shared-embed-20261017.json).

[Sealed shared-launch candidate](HARNESS-SHARED-PROFILES.md#sealed-shared-launch-candidate--october-17)
qualifies **22103e61 / 20261017-151405-6c6b7080**, artifact 63ea2dd8…da5c08:
24,759 inputs/1,143 compiled; source/ordinary/sealed each 29 Node/77 Python,
plus 11 overlapping declared-interpreter binding cases. Unselected; actual MX
reviews remain 97d95d58 with unchanged owner data/launchers/services. Matching
installed clients, explicit mobile/custom/review mapping, fresh full cold backups
and real existing-bank/busy/restart/rollback acceptance remain. CI 39035553761
is live, no whole-workflow approval. [Record](../release/harness-shared-launch-package-20261017.json).

[Managed shared launch binding](HARNESS-SHARED-PROFILES.md#managed-shared-launch-binding--october-17)
adds source-only selected state/data for Native/managed Browser/mobile, guarded
cold activate/reverse and opt-in backed-up Browser registration. Source focus
29 Node/77 Python passes; generated real host handshake/writes/restart and busy
reader refusal pass. No installed bootstrap/selection changed; aaf7af4c sealed
export candidate lacks these new changes. Existing custom/mobile and Harness
review entrypoints still need adoption, fresh sealed qualification/cold backups
and actual cutover/rollback. Installed main/pilot remain 97d95d58; no extra transfer.
Aaf7af4c CI ends 2,140 root passes/zero failures/53 skips, Browser128 and native
1,079 cases/45 skips, then existing public Office source/rebuild packaging refusal.
[Source record](../release/harness-shared-launch-20261017.json).

[Sealed legacy export](HARNESS-SHARED-PROFILES.md#sealed-export-candidate-and-deployment-boundary--october-17)
qualifies unselected **aaf7af4c / 20261017-140650-7496bf2d**, artifact abba662e…d36ce,
24,755 inputs/1,143 compiled. Source/ordinary/sealed 27 each; ordinary packaging 41,
sealed Python 61 and seven overlapping declared-interpreter export cases pass.
All owner state/selections/services remain exact; installed reviews still 97d95d58.
Actual old packaged Browser 0.2.11 handshake is refused by sealed 0.2.13; matching
handshake succeeds, no network/model/service call. Actual loaded-owner extension
identity remains unknown. Existing Linux Desktop inherits shared env; all Native,
Browser and review entrypoints still need explicit managed paired launch binding.
Do not execute the source-only Browser registrar inside a sealed artifact.
New-code normal CI 39031629464 used branch dispatch; its terminal result is above. Preserved
6abfee80 PR CI 39030296212 ends with root 2,135/zero failures/53 skips, Browser 128,
then the existing public Office source/rebuild packaging refusal. No whole-
workflow pass or installed promotion. Fresh cold backups,
actual export/adoption/busy veto/rollback and pilot feedback gates remain.
[Record](../release/harness-legacy-shared-export-package-20261017.json).

[Cold legacy shared export](HARNESS-SHARED-PROFILES.md#dedicated-legacy-store-preparation--october-17)
adds inspect-legacy/export-legacy for known prompt/memory DBs and engine JSON
from a stopped mixed app root into a new absent dedicated root. Source stays
exact; no launcher/service/model work. Under-lease absent-destination enforcement,
source-change/journal/schema/link/owner refusal and existing fenced recovery pass.
Source/ordinary 27 each plus Python 20; authored populated-cache Native recall,
503 search outage and restart preserve identities/jobs/charges. Ordinary copy is
unsealed/unselected (1,143 compiled/23,595 unchanged base inputs), not installed.
No real store export, owner update or further transfer. The sealed follow-up
above supersedes this source-only package gap; guarded cold cutover/rollback
remains, and prior online clones are not adoptable. [Record](../release/harness-legacy-shared-export-20261017.json).

[Current MX readiness / Agent alignment](HARNESS-MX-READINESS.md) retains all P0/P1
requirements and ten scenarios. Installed main/pilot stay 97d95d58. Actual Native,
loaded Browser and original Harness writing editors now pass shared edits,
instructions, conflict/draft preservation and managed cold reopening on authored
data: source/exact installed two each. The actual older Native UI passes with
matched current services/Browser, but its cold helper admits a duplicate data owner
(negative control); its packaged Browser stays Connecting. No actual loaded-owner
Browser qualification, live shared-store adoption or extra project transfer is
claimed. [Writing evidence](../release/harness-writing-client-qualification-20261017.json).
Agent still has a separate store/person, old helpers and a mixed app/data root.
The frozen offline snapshots remain archive evidence, not adoptable cold backups.
Next prepare matching clients/companions, dedicated paths and fresh cold
backups; qualify existing-bank recall/outage and guarded immutable cutover/rollback.
Pilot feedback gates further transfers; excluded projects remain in DSH.
Normal bfe8dc94 Linux SDK passes; Debian ends 2,132/one archived Fleet inspector
failure/53 skips before packaging. Focused local Fleet three pass without changes;
cause unresolved, no whole-suite approval. Mac fails/Windows cancelled.
Voice/later OS/DSH retirement remain deferred/open.

[Current MX app and launch](HARNESS-MX-FEEDBACK.md#current-mx-review--october-17)
remain **97d95d58 / 20261017-095821-fb78d6df**, with the original DSH GUI and
default Office engine. No additional owner project transfer is authorized before
pilot feedback; voice and later OS work stay deferred.

[Historical Branch test lifecycle](HARNESS-BRANCH-CONTROLS.md#historical-branch-test-interception-lifecycle--october-17)
corrects a queued CDP continuation/Fetch-disable race without filtering errors.
Both original v1/v2 cases pass; prior 1417db62 Debian ends 2,127/one failure/52 skips
before packaging. Product code is unchanged. Current c351558f normal CI continues
with its existing test revision; this test/docs-only checkpoint preserves that
run and claims no whole-workflow approval.

[Stopped-cleaner private package](HARNESS-OFFICE-PREVIEWS.md#stopped-cleaner-private-package--october-17)
qualifies source/ordinary/exact sealed 304 each, package 41/43 Python, plus two
exact-sealed original historical Branch GUI cases. Unselected release
**20261017-124857-6306bf21**, app 248828e6 / runtime c351558f, artifact c35084df…796057,
verifies 24,747 inputs/1,140 compiled files. Actual native24/ThinGUI and constrained
container 24 / two explicit manager skips also pass. Both installed reviews above,
all 36 protected file sets/shared state/services remain exact. No owner update,
inference or transfer. This fixes the stopped admitted-cleaner window; startup/
publication/durability/corpus/security/public gates and explicit managed-backend
selection/adoption/rollback remain. Current c351558f Linux SDK passes; Debian continues; test/docs 248828e6
preserves that run. [Evidence](../release/office-rebuild/stopped-cleaner-package-qualification-20261017.json).

[Corrected private Office package](HARNESS-OFFICE-PREVIEWS.md#corrected-private-package-qualification--october-17)
qualifies runtime **1417db62** in source/fresh ordinary/exact sealed **300 Node**
each (45 files/19 Chromium, two workers/no skips). Each package also passes
41 packaging/43 Office Python checks. Unselected release
**20261017-123104-dba3acbf**, artifact **bd72197a…f874f5**, verifies all
24,744 inputs/1,140 compiled files. Existing Thin engine/actual original GUI also
passes; no engine rebuild or owner adoption. Installed owners remain above,
with all 36 protected file sets/shared state/services preserved. Failed carrier
**20261017-115954-59433a62** stays rejected/immutable. The correction serializes
metadata writers and hard-kills a stopped helper at the existing ten-second
Node bound; live/held/foreign root guards remain. Linux SDK passes; hosted Debian
continues, Mac matrix fails separately. Full hosted/source/third-party/public
packaging, explicit backend selection/adoption/rollback, startup/power-loss and
wider corpus/security remain. [Evidence](../release/office-rebuild/corrected-package-qualification-20261017.json).

[Rich Office comparison](../release/office-rebuild/README.md#rich-document-and-original-gui-comparison--october-17)
passes six authored formats/16 pages through both actual providers: required text/
exclusions, page/image/font/cache/source and identical 96-DPI raw pixels. Actual
original GUI/Thin Host passes rich three-page DOCX/font details/zoom/reload/error/
Retry/recovery/narrow close, with exact native/history/request logs. Kernel opens
confirm three converter Thin Wasm reads plus one identity-hash read, zero default
Wasm opens/unresolved calls. Zero observed GUI errors/unexpected HTTP destinations;
synthetic seed only/no real inference. All owner files/shared state/seals/services
remain. These are operator diagnostics, not an installed/default engine update.
Rich Calc/Impress GUI, large/custom-font/resource/security/source-distribution and
promotion remain open; public gate stays intact.
[Evidence](../release/office-rebuild/rich-documents-qualification-20261017.json).
The preceding 90dd25ef Linux SDK job passes; Debian 39013782461/117341843619
continues. This operator-only diagnostic/docs commit preserves that run with the
skip instruction; no compiled app/automatic test or new-head acceptance changes.

[Office runtime source companion](../release/office-rebuild/README.md#emscripten-runtime-source-companion--october-17)
retains the pinned public Emscripten archive/eleven notices and verifies 4,890
selected source files. Two SDK version/revision overlays are explicit. The final
link response's fifteen system libraries/one startup object match; all three Core
submodules are empty with help/dictionaries omitted and en-US-only resources.
Independent integrity/source/link/notice verification covers both exports' 139
files; 34 Python/no skips pass. No engine build/default or installed update; both
MX reviews/shared state/seals/services remain. Preceding 48f3d51e Linux SDK CI
passes. Complete source delivery/rebuild/third-party coverage, broader Office
acceptance and promotion remain; public packaging stays refused.
[Evidence](../release/office-rebuild/runtime-inputs-qualification-20261017.json).

[Completed-build Office source/notice export](../release/office-rebuild/README.md#completed-build-source-and-notice-export--october-17)
reproduces both generated licences and retains 123 verified files/65 pinned
externals/59 unpacked receipts. Direct Git-blob archives preserve all 149,173 Core
and 138 Emsdk files, including 58 schema files omitted by the initial `git archive`
attempt. The separate patch reconstructs 33 changed Core files exactly; the first
export and failed regression remain. Source/export/notice/packaging cohort passes
24 Python/no skips. No builder restart or default/installed engine update; owners,
all 36 protected file sets/shared state/seals/services remain. Runtime/toolchain/
submodule/source delivery and wider Office acceptance still need closure; public
packaging remains refused. [Evidence](../release/office-rebuild/source-inputs-qualification-20261017.json).

[Historical capture decoder preflight](HARNESS-DSH-LEGACY-FAMILIES.md#decoder-prerequisite--october-17)
declares `zstd` in the Debian runtime dependencies and checks it before DSH client
creation/source capture. Missing decoder produces a clear operator error, zero
DSH connections/source changes/output. Corrected source passes **52 Python /
90 Node**, no skips; two preceding negative cases fail on the old source. Actual
control metadata includes the dependency; Office public packaging remains refused.
No compiled runtime/GUI or installed owner update, model inference or further
project transfer. Both reviews stay fcf9d32a / 20261017-081210-48ea82e1, with all
36 protected file sets/shared state/seals/services preserved. Normal new-source
CI remains separate from the completed fcf9d32a Linux qualification.
[Evidence](../release/harness-dsh-decoder-preflight-qualification-20261017.json).

[Current source-built Office GUI diagnostic](HARNESS-OFFICE-PREVIEWS.md#current-original-gui-with-the-source-built-engine--october-17)
passes five unchanged Office cases plus two neighbouring PDF/spreadsheet GUI
cases in an unselected fcf9d32a-based copy. Actual final-rule producer/assets/
source diffs verify; no engine build restarts. Kernel file opens confirm the
source-built Wasm is used, with zero default Wasm opens. The initial missing
fixture wrapper failure remains; unchanged fixtures fix it. No owner/default
engine change or new visual/complex-document/source-notice/public approval.
Three completed prior test copies are safely removed; both seals/backups/logs/
failed caches and current owner state remain. [Evidence](../release/office-rebuild/current-gui-qualification-20261017.json).
Current fcf9d32a Linux SDK and full test/desktop stages pass: root 2,102/0 fail/44
skip, Browser 128/0/0, native 1,052 run/45 skip/OK. Public Debian packaging remains
refused by the intact Office exact-source/rebuild gate; installed-package/browser
artifact jobs are skipped. Both MX owners stay on fcf9d32a / 20261017-081210-48ea82e1.

[Current MX review](HARNESS-MX-FEEDBACK.md#current-mx-review--october-17) now runs
**fcf9d32a / 20261017-081210-48ea82e1** in both actual main/pilot owners. The empty
paused-queue Resume control is hidden; real waiting work retains its original
controls. Source/ordinary/exact sealed each pass **238 Node / 41 Python**, 29 files/
eleven Chromium, two workers/no skips; 1,120 compiled matches/24,697 sealed inputs.
Guarded adoption verifies 418 backup files/four conversations/all 36 original
prefixes; only eight close/36 startup MCP metadata records append. Shared state,
menus/selections and GPU/voice settings remain; registry sixteen. Both actual
Plugins GUIs and warm openers pass without owner inference/settings/extra migration.
[Evidence](../release/harness-queue-controls-qualification-20261017.json).
The prior d531ba6c full root (2,101 pass/0 fail/44 skip), Browser (128 pass) and
native (1,052 run/45 skip/OK), setup/recovery/desktop stages pass. Its public Debian
packaging correctly refuses unqualified Office exact-source/rebuild redistribution;
that gate stays intact. Normal fcf9d32a CI runs; this docs/JSON-only checkpoint
preserves it and claims no new-head/whole-workflow acceptance. Owner pilot feedback
still gates more transfer; voice/later platforms stay deferred.

[Queue control correction](QUEUE-AND-STEERING.md#empty-queue-resume-control-and-live-tool-steering--october-17)
hides Resume for an empty paused queue while retaining real waiting-work controls.
The actual GUI regression reproduces the old error; source/fresh ordinary each
pass **238 Node / 41 Python**, 29 files/eleven Chromium, two workers/no skips,
1,120 compiled matches. Runtime bytes stay unchanged; exact-seal qualification/
adoption remain pending and both reviews still run ee80c054. Actual original-GUI/
Qwen steering on that earlier seal lets the same executing command finish once,
then delivers the correction in its turn and the follow-up in the next. Initial
strict cold-observation equality remains failed on typed load/close records;
read-only postflight verifies exact old prefix and those appends, no replay or
inference. Linux SDK d531ba6c passes; full Debian still runs. Owner data/settings/
PIDs and GPU/voice state verify. [Evidence](../release/harness-queue-controls-qualification-20261017.json).

[Live running-tool Stop](QUEUE-AND-STEERING.md#live-pi-running-tool-stop-and-cold-inspection--october-17)
now qualifies actual sealed ee80c054/original GUI/Qwen during a controlled native
bash command: shell/sleep terminal after Stop, partial write preserved, native
abort and unknown action status retained. Cold reopen leaves the queued input
paused with exact history/journal and no inference; explicit Resume reads once,
without bash replay. Two inputs/three captured requests/four page mutations,
zero browser/HTTP/runtime errors. The final model prose incorrectly says sleep
never ran; retained process evidence proves interruption after startup, so full
semantic accuracy is not claimed. Both owner reviews/all 36 protected sets,
shared state, seals and GPU/voice settings remain unchanged. One scoped test
companion is retired. [Evidence](../release/harness-running-tool-stop-qualification-20261017.json).
Docs/JSON only; normal d531ba6c CI continues, no new-head/full-workflow acceptance.

[Linux CI correction](../tests/README.md#linux-harness-ci-prerequisites-and-driver-qualification--october-17)
responds to the terminal d8f95b52 Debian failure (64 failures, 14 files): declare
zstd/desktop-file-utils, fix MCP replacement-control readiness, target the actual
Plugins overview folder switch, advertise the metrics fixture model and wait for
an editable/focused/saved composer draft. Three failures reproduce locally; the
hosted disabled Send timing does not. Corrected four files pass 14/14; all prior
failure files plus six related plugin/route files pass **133/133**, two workers/no
skips. Normal hosted qualification remains separate. Runtime and both installed
MX reviews remain **ee80c054 / 20261017-071945-90183f89**; no owner inference or
further transfer. [Evidence](../release/harness-linux-ci-qualification-20261017.json).

[Live original Wiki ingest](HARNESS-PLUGIN-PARITY.md#live-original-wiki-ingest-and-explicit-fallback--october-17)
now verifies actual sealed ee80c054/original GUI/Qwen: one approved skill input,
three exact Allow once approvals, two linked source/concept pages, native
frontmatter/index/log/manifest and one hot-cache write, with immutable raw source.
Two native Wiki receipts complete; cold native/display/observation/vault bytes
remain exact without inference. The fixture refuses an `edit` before effect;
the model re-reads the unchanged cache, uses approved `write` and discloses the
fallback. The blanket no-tool-errors driver remains failed; a separate read-only
postflight verifies target state without replay. Earlier driver failures remain.
No product code/update or owner data changes: both PIDs/all 36 protected sets,
sixteen recorded owner Wiki files, shared rows, registry fourteen, menus/selections
and GPU/voice settings verify. All eight audited authored profiles have no remaining
actors; private evidence is retained. [Record](../release/harness-wiki-ingest-live-qualification-20261017.json).
This evidence-only documentation commit preserves ongoing validation with GitHub's
skip instruction; no new-head/whole-workflow/merge acceptance is claimed.

[Interrupted-response context](AUGMENTOR-HARNESS.md#model-context-after-an-interrupted-response--october-17)
addresses an actual b1 original-GUI/Qwen failure: Resume reads the new file, then
the model restarts the old numbered task. The effective provider request omits
the aborted assistant and has no interruption explanation. A public SDK per-turn
system note now derives only from the selected native aborted-response boundary,
preserves all history and allows explicit continuation without claiming rollback.
Source check/build and source/fresh ordinary/exact sealed each pass **229 Node /
41 Python** (23 files/five Chromium, two workers/no skips; 1,120 compiled inputs
match). Original GUI/actual Qwen passes five inputs/eight page mutations, same-turn
steering, paused cold reopen and explicit one-time resume/two reads, with the note
in both provider bodies and zero browser/HTTP/runtime errors. Exact results are in the
[qualification record](../release/harness-interrupted-context-qualification-20261017.json).
Both owner reviews now run **ee80c054 / 20261017-071945-90183f89**, after 418 verified
backup files/installed-opener adoption. Four conversations/all 36 original prefixes,
shared data/settings, menus/selections and GPU/voice states remain; only eight close
and 36 startup MCP metadata records append, registry fourteen. Both Plugins panels
pass without private profile reads/settings/agent actions. All **24,693 sealed
inputs** verify, warm opens retain both new owners. No owner inference or further
real migration. Earlier driver/source-wrapper failures remain recorded; GUI source
and layout stay unchanged. Hosted/physical and owner pilot feedback remain separate.

[Live Qwen queue/steering/Stop](AUGMENTOR-HARNESS.md#live-qwen-queue-steering-and-stop--october-17)
passes two cases on exact sealed **b1edf4d2 / 20261017-061143-d0c0fc29**:
five authored inputs/four turns, same-turn correction, next-turn follow-up,
two successful reads, stale-turn/duplicate refusal, Stop pause, cold no-replay
and explicit one-time resume. Actual RPC controls/provider generation are tested;
physical GUI and executing-tool interruptions are separate. No runtime code,
owner app/model settings or additional real migration changes. Postflight retains
both owner PIDs/all 36 protected file sets, shared rows, registry twelve, menus,
selections, both seals and GPU/voice states.
[Aggregate evidence](../release/harness-live-queue-qualification-20261017.json).

[Shared prompt CI prerequisites](HARNESS-SHARED-PROFILES.md#shared-prompt-ci-startup-prerequisites--october-17)
correct the Home smoke profile’s unprotected parent and install the existing locked
websocket prerequisite in clean SDK interpreters. Fresh Python 3.13.5 passes ten
Node consolidation/reopen cases; 23 prepared Python cases and an actual cold
prompt-client/writable-parent control pass. Runtime/security policy and both MX
reviews remain unchanged. Hosted **Home container and full Linux SDK jobs pass
on 802ed9b3**. Broader workflow/matrix acceptance remains separate: Debian and
Windows SDK are still running at observation; macOS fails offline import/cold
continuation, cause not diagnosed in this MX checkpoint. Final read-only checks
retain both review PIDs/all 36 protected file sets, shared rows, registry twelve,
menus/selections, both seals and Qwen/GPU/voice settings.
[Evidence](../release/harness-shared-prompt-ci-qualification-20261017.json).

[Packaged privacy lifecycle](PI-PRIVACY.md#packaged-mx-lifecycle-network-qualification--october-17)
now observes the actual unchanged e37d79b6/b1edf4d2 Host trees and original GUI:
six packaged plus two default-source fresh/cold/upgrade/rollback phases, eight
explicit synthetic model calls, zero unexpected IP/page destinations. Final
20-case cohort plus current/source matrix checks pass; both seals and all 1,120
compiled source inputs match. The Linux source gate runs automatically and now
requires `strace`; future pins still need qualification. Both MX owner PIDs/all
36 protected file sets/hashes, shared rows, registry twelve, menus/selections and
GPU/voice settings remain exact. Tests/CI/docs only: no app update/restart or
additional migration. [Evidence](../release/harness-packaged-privacy-qualification-20261017.json).

[Connected tools settings](MCP-TRANSPORT.md#connected-tools-panel-in-the-original-plugins-page--october-17)
now groups On/Off, sign-in and reconnect, with advanced tool access/JSON and
separate technical evidence. Both themes at 1280/640/420/320 widths pass footer,
contrast, hit-area and focus checks. Inspection’s shared CSS and two missing
transitive asset routes are fixed without exposing arbitrary files. Source,
fresh ordinary and exact sealed each pass **129 Node / 41 Python** (36 files,
nine Chromium cases, two workers/no skips); all **1,120 compiled files** match.

Both actual MX reviews now run **b1edf4d2 / 20261017-061143-d0c0fc29** after guarded
shutdown, verified shared/pre-shutdown/full cold backups (**418 regular files**)
and installed-opener startup. All four conversations, 36 authoritative prefixes,
12 prompts and 19 captured memory records remain; only typed connection metadata
appends. Actual Plugins overview and new default detail panel pass in both owners
with zero browser errors, private profile reads, settings or agent actions.
Advanced/technical sections start collapsed and the footer stays visible. All
**24,689 sealed inputs**, original menu assets/locations, Qwen/GPU/voice states
and production/earlier Preview selections verify; registry revision twelve.
[Exact evidence](../release/harness-mcp-settings-qualification-20261017.json).
No further real migration; owner pilot feedback, physical use and later platforms
remain separate. Voice stays deferred.

### Preceding local-model identity checkpoint

[Local model identity](HARNESS-LOCAL-MODEL-ROUTES.md) now refuses an inactive
local profile before prompt dispatch and checks reported response IDs before SDK
tool normalization. Source, fresh ordinary and exact sealed each pass **576 Node /
92 Python** (74 files/nineteen Chromium/26 GUI cases), two workers/no skips;
1,120 compiled files match, eight public-codec/native proof groups and the same
five frozen historical preparations pass. A bounded actual-Qwen source probe
confirms inactive-alias zero POSTs and matching raw response IDs.

Both actual **main and pilot reviews now run e37d79b6 /
20261017-055628-b9afa698** after verified pre-shutdown/shared SQLite/full cold
backups (**416 files**) and guarded installed-opener startup. All four conversations,
36 original authoritative prefixes, twelve prompts and nineteen captured memory
records remain; only typed MCP close/new-connection metadata appends. Both actual
Plugins pages expose On/Off and usable overview switches with zero console/HTTP
errors. Original menu locations and all existing owned asset bytes verify after
a caught registration-namespace correction; registry revision ten. All **24,686
sealed inputs**, Qwen settings/PID and other GPU/voice states remain exact.
No owner model request, additional migration, production update or public binary.
[Code/package evidence](../release/harness-local-model-route-qualification-20261017.json),
[actual review adoption](../release/harness-local-model-route-owner-review-20261017.json).
Owner pilot feedback still gates wider migration; voice/later OS remain deferred.

[Live recovered-history continuation](HARNESS-DSH-HISTORICAL-IMPORT.md#live-qwen-continuation-on-the-sealed-mx-candidate--october-17)
passes on exact sealed **20261017-045822-6b886151 / d157ffe1** with the actual
saved local Qwen route: historical reply cuts, original GUI Send/Allow once,
cold recall and one owned file round trip. Five positive turns plus one preserved
unanswered-approval refusal yield four successful reads/one successful write.
Qwen is restored through the existing GPU manager with saved tuning unchanged;
other GPU/voice service PIDs/states stay exact. All 24,679 candidate inputs and
both reviews/all 36 protected files, PIDs, registry and selections verify.
No owner app update or additional real migration; source code stays unchanged.
[Live evidence](../release/harness-dsh-live-continuation-qualification-20261017.json).

[Current full-catalogue readiness](HARNESS-DSH-MIGRATION-PILOT.md#current-full-catalogue-readiness-with-historical-archives--october-17)
now verifies **28 projects / 106 parent conversations / 48 archived child logs**
against sealed **20261017-045822-6b886151 / d157ffe1**. Fresh standard cuts and all
77 legacy physical logs/current assets match; catalogue organization and source
witnesses stay stable. One project/one conversation has an unavailable folder;
one workspace is empty. Both owner catalogues contain a credential-ready default;
this is configuration metadata, not live inference proof. No transfer, target, restart, runtime or GUI
change; both reviews/all 36 protected files, PIDs, registry, selections and seals
remain exact. Owner pilot feedback and guarded adoption remain required.
[Aggregate evidence](../release/harness-dsh-current-readiness-20261017.json).

[Historical admission](HARNESS-DSH-HISTORICAL-IMPORT.md#historical-settlement-and-interrupted-seed-admission)
now prepares all five same-frozen recovered projects: **42 parents / 35 archived
descendants / 28 images**. The preceding sealed `9cf713a8` reproduces all five
first refusals against the identical manifests. Complete-v3 direct-child
capabilities admit migration-appended catalogues, exact quoted closing proposals
stay inert, inherited notices require captured ancestor ownership and the verified
seed cut, and interrupted compaction requires the exact adjacent seed form.
No future event, child ownership, completion or old job is invented.

Source build/type-check, fresh ordinary and exact sealed each pass **525 Node / 92 Python** (65 files/seventeen
Chromium/24 GUI cases), two workers/no skips; eight public-codec/native groups,
actual SDK/original GUI continuation and dedicated v3 cold relocation pass with
authored data. Shipped-code eight-group proofs and the same five frozen
preparations pass in both packages; 1,117 compiled inputs match. Private unselected
**20261017-045822-6b886151 / d157ffe1** verifies **24,679 sealed inputs**.
Completed temporary copies were removed; exact candidate/inputs/evidence remain.
The exact candidate hash and source/test membership are in the
[admission record](../release/harness-dsh-historical-admission-qualification-20261017.json).
Both owner reviews/all 36 protected regular files, PIDs, seals and selections
remain unchanged. No extra real transfer, restart or model work. The older 23/64
catalogue scan is historical; fresh source cuts/folders/models and owner pilot
feedback remain before wider migration. MX first; voice/later OS deferred.

The archive-only checkpoint below is superseded for historical admission and
dedicated v3 cold relocation; its dated qualification remains intact.

[Native recovered-history archives](HARNESS-DSH-HISTORICAL-IMPORT.md) add v3 envelopes with original compressed logs, derived segments and assets registered once. Source/ordinary/exact sealed each pass **490 Node / 92 Python** (58 files/sixteen Chromium/21 GUI cases), with 1,117 compiled inputs matching and shipped-code public-codec/native proofs. Private unselected **20261017-041731-e0f51dd5 / 9cf713a8** verifies 24,678 sealed inputs. All five real families export/read v3 within bounds but still refuse settlement-before-catalogue or compaction forms during complete preparation; readiness stays 23/64. Public v3→v4 appends missing catalogues at finish. Continue explicit historical admission/cut tests and dedicated v3 native relocation, not a broad bypass. Both reviews/all 36 protected file sets/hashes, PIDs, selections and 24,615 running sealed inputs remain exact; no update/transfer/owner model work. Keep the pilot-feedback gate. [Qualification](../release/harness-dsh-historical-import-qualification-20261017.json).

[Recovered-history assets](HARNESS-DSH-LEGACY-ASSETS.md) pass for all five frozen legacy families: 28 images / 34 occurrences, no referenced files. Authored binary/empty/20 MiB files and child-only images qualify separately. **90 Node / 9 Python helper / 16 licence-boundary-notice cases**, 9 pipeline groups and app type-check pass. Native import still refuses the intermediate formats; readiness stays 23 projects/64 parents. Largest combined input is 255,268,957 bytes: the native archive contract must reuse event segments once, preserve originals/provenance and hydrate wrappers on read. Both reviews/all 36 protected files, PIDs, selections and seals remain exact; no update/transfer/model work. [Evidence](../release/harness-dsh-legacy-assets-qualification-20261017.json).

[Historical DSH source families](HARNESS-DSH-LEGACY-FAMILIES.md) now capture/recompute all five formerly reader-blocked projects: **42 roots / 35 descendants / 80,992 derived records**. Retained originals and direct-child facts pass; no assets/native import or ready-count increase. **65 Node / 20 family Python / 8 fetch / 16 licence-boundary-notice cases**, 16 parser and 7 pipeline groups plus app type-check pass. Both reviews/all 36 protected files, PIDs, seals and selections remain exact; no transfer/update/model work. Continue with assets, archive coordinates and synthetic native continuation; retain owner pilot-feedback gate. [Evidence](../release/harness-dsh-legacy-family-qualification-20261017.json).

[Legacy descriptor-v2 offline proof](HARNESS-DSH-MIGRATION-PILOT.md#legacy-descriptor-v2-offline-format-proof--october-17)
reuses 51 pinned public MIT format modules without a Host/agent loop. An authored
validator preserves the known old descriptor; its August schema reference is
BSD-3-Clause and correctly attributed. Live/archive fetches verify 52 inputs;
14 format groups, 30 Node / 24 Python cases and app type-check pass. The same
frozen log refuses baseline and passes the historical profile, with original
bytes/descriptor preserved. Complete family/provenance and project integration
remain; readiness stays 23 projects/64 conversations. No app update/transfer;
both owners/all 36 protected files and selections remain exact.
[Evidence](../release/harness-dsh-legacy-format-qualification-20261017.json).

[Full DSH readiness refresh](HARNESS-DSH-MIGRATION-PILOT.md#full-migration-readiness-refresh--october-17)
checks all **30 projects / 107 parent conversations** against the qualified sealed
converter: **23 projects / 64 conversations** pass preparation, with 13 archived
child logs captured. Five projects/42 conversations are gated by DSH's legacy
reader, one folder is unavailable, and one workspace is empty. No real transfer,
model work or runtime/GUI update; both owners/all 36 protected files, registry,
selections and seals remain exact. Pilot feedback/adoption gates remain.
[Aggregate evidence](../release/harness-dsh-readiness-20261017.json).

[Retained recovery identities](HARNESS-DSH-MIGRATION-PILOT.md#recovery-identities-after-dsh-migration--october-17)
separate a synthetic message ID's ordinal from current event/citation coordinates,
following public DSH migration behavior. The same frozen four-parent real export
now passes complete read-only preparation; no transfer or model work.
Source/ordinary/exact sealed each pass **376 Node / 55 Python** (53 files/
sixteen Chromium files), with 1,114 compiled inputs matching. Private unselected
**20261017-025154-ba9a5767 / 0a7b15f7** verifies 24,644 sealed inputs.
Both owners/all 36 protected files, registry and selections remain exact.
Original GUI, running reviews and the owner pilot-feedback gate remain unchanged.
[Evidence](../release/harness-dsh-recovery-identity-qualification-20261017.json).

[Recorded DSH argument failures](HARNESS-DSH-MIGRATION-PILOT.md#recorded-tool-argument-errors--october-17)
preserve attested v4 validation errors as labelled history with exact argument
text in the original Chat/Trajectory. No replay or fabricated argument object.
The same four-parent real export passes the argument check but still refuses a
separate recovery format; it is not ready for transfer. Source/ordinary/exact
sealed each pass **345 Node / 55 Python** (fifty files/fifteen Chromium files), with 1,114 compiled files matching. Private unselected
**20261017-024110-584cc337 / 016f44ce** verifies 24,643 sealed inputs;
both owners/all 36 protected files, registry and selections remain exact.
Existing reviews and the pilot-feedback gate remain unchanged.
[Evidence](../release/harness-dsh-arguments-qualification-20261017.json).

[Legacy child settlement reasoning](HARNESS-DSH-MIGRATION-PILOT.md#legacy-child-settlement-reasoning--october-17) preserves documented older manager notices as attributed historical data, with no invented human/provider turn or live child. One identical real export/four parents now passes corrected preparation after refusing the preceding converter. Source/ordinary/exact sealed each pass **190 Node / 47 Python**; private unselected **20261017-005619-4a45cc63 / 335df05a** verifies 24,631 sealed/1,108 compiled inputs. Both owner PIDs/all 36 protected regular files, registry and selections stay exact; no adoption or further transfer. Owner pilot feedback still gates further transfers. [Evidence](../release/harness-dsh-settlement-qualification-20261017.json).

[Complete segmented DSH bundles](HARNESS-DSH-PROJECT-BUNDLES.md) preserve large histories/images with checksummed objects, exact original lookup and historical branching. Source/ordinary/exact sealed each pass **174 Node / 47 Python**, including original v1/v2 GUI flows; 1,108 compiled inputs match. Private unselected **20261017-003712-3e22586d / 7372061b** verifies 24,630 sealed inputs. Five more real projects/seventeen parents/four children now export completely; two projects/five parents pass read-only preparation. Source formats and two source-observation failures remain. Both owner PIDs/all 36 protected regular files, registry and selections stay exact; no owner transfer or update. Adoption and pilot gates stay explicit. [Evidence](../release/harness-dsh-bundle-qualification-20261017.json).

[Compact DSH exports](HARNESS-DSH-MIGRATION-PILOT.md#compact-project-export--october-17) remove indentation overhead without truncating history or raising bounds. Three formerly oversized exports now fit; two projects/seven parents pass read-only preparation, while a third still refuses malformed tool arguments. Source qualification: 23 exporter tests and 66 migration cases. Source-only; running reviews and further-transfer gates remain unchanged. [Evidence](../release/harness-dsh-compact-qualification-20261017.json).

[Setup-only DSH conversations](HARNESS-DSH-MIGRATION-PILOT.md#setup-only-conversations--october-16) now preserve unused roots alongside completed conversations without old grants/work or invented chat. Seven same-byte real exports/twenty-one parents, including sixteen setup-only roots, refuse the preceding converter and pass corrected preparation. Source/ordinary/exact sealed pass **120 Node cases** (twenty-one files/eight Chromium) and **35 Python** each, two workers/no skips/unchanged bounds. Exact public SDK snapshot persistence handles deferred custom-only files; first explicit SDK work/native reply branching/cold and original empty-composer GUI qualify. All original GUI/native prefixes survive; only typed current persona/thinking metadata appends during SDK preparation. Both running owners/all 36 protected inputs/shared data/selection stay unchanged; all 24,615 existing sealed inputs verify. [Evidence](../release/harness-dsh-setup-qualification-20261016.json). Private unselected **20261016-232907-d1ee67b2 / eeb10814** verifies **24,620 sealed/1,102 compiled inputs**; adopt it before wider migration, and wait for owner pilot feedback before extra transfers. Other formats/voice/later OS gates remain.

[Standard DSH checkpoint framing](HARNESS-DSH-MIGRATION-PILOT.md#standard-checkpoint-framing--october-16) fixes a real migration refusal using the pinned public MIT framing contract, exact block fingerprints and unchanged summary bodies. Source/ordinary/exact sealed pass **104 Node cases** (eighteen files/seven Chromium) and **35 Python** each, two workers/no skips/unchanged bounds; ten new cases cover multipart content, injection rejection, actual SDK continuation and historical framed reply cuts. Three same-byte real exports/six parents now pass read-only preparation after failing the preceding sealed converter. Initial 30-project/107-parent assessment and remaining first refusals are recorded. Both owners/all 36 protected inputs/shared rows/selections and all 24,615 existing sealed inputs stay exact. [Portable qualification](../release/harness-dsh-checkpoint-frame-qualification-20261016.json). Private unselected **20261016-230037-48cf9df1 / 51f6e3e6** verifies **24,619 sealed/1,102 compiled inputs**; adopt it before wider migration; owner pilot feedback still gates any additional transfer. Voice/later OS remain deferred.

[Real main MX cold reopen](HARNESS-MX-FEEDBACK.md#real-mx-main-review-cold-reopen--october-16) passes through the installed stable opener: guarded shutdown/actual exit, 53 verified full cold backup files, one lifecycle startup and two concurrent warm opens. The pilot stays running. Main/three pilot conversations, all shared prompt/memory/eligibility/job/settings rows, engine configuration, registry six and production/earlier Preview selections survive. All original native prefixes remain exact; one of 36 protected files appends only four close/eighteen reopened MCP metadata records. Search/Wiki apply, nine skills and Playwright/Blender's 24/26 tools return; original GUI has zero console/HTTP errors and no model/tool/settings action. Same **20261016-220504-b91df2e4 / 1633e00f**, all **24,615 sealed inputs** verified. [Portable record](../release/harness-owner-cold-reopen-review-20261016.json). Main now has a fresh private link; use its stable opener. Physical browser/menu and owner pilot acceptance remain open; no further migration or rollout.

[Search in both MX reviews](HARNESS-PLUGIN-PARITY.md#existing-mx-review-search-verification--october-16) is already On in keyless mode and applied, with usable original overview switches. Source/exact packaged each pass **19/19** Search cases across four files/one Chromium file, two workers/no skips/unchanged deadlines. Packaged direct public search and Debian page fetch succeed without API keys or model calls; actual review GUI reads have zero console/HTTP errors. All **24,615 sealed inputs**, running owners and Search snapshots verify unchanged on **20261016-220504-b91df2e4 / 1633e00f**. No app/config update, restart or further migration is needed for this checkpoint. [Portable evidence](../release/harness-owner-search-review-20261016.json) distinguishes direct-tool/network checks from model/owner acceptance. Pilot feedback and broader daily-use/API/outage qualification remain open; MX first, voice/later OS deferred.

[Existing MCP connections](MCP-TRANSPORT.md#existing-dsh-mcp-configuration-in-mx-reviews--october-16) now appear in both MX reviews: Playwright/Blender enabled with 24/26 discovered tools, two Comfy endpoints/Unreal stored disabled after unreachable checks. Private unselected **20261016-220504-b91df2e4 / 1633e00f** verifies **24,615 sealed/1,102 compiled** inputs; source/exact packaged each pass **28/28 Node** (twelve files/three Chromium/one Qt) and **41 Python** cases. Explicit Playwright isolated mode passes two-client localhost/cookie/private-temp checks; implicit defaults reproduce a shared-profile collision. Guarded adoption verifies **410 cold backup files/34 protected inputs**; subsequent one-write-per-profile configuration preserves original native/display prefixes, with 38 new typed metadata/notice entries and four verified cache updates. Four conversations, Wiki/shared data/permissions/installed selection survive; registry six. [Portable evidence](../release/harness-owner-mcp-review-20261016.json). No owner project/model work or further real project transfer; service/application/physical/later-OS and pilot gates remain.

[Existing Wiki vault adoption](HARNESS-PLUGIN-PARITY.md#existing-owner-wiki-vault-in-the-mx-reviews--october-16) connects both MX reviews through revisioned configuration/SDK reload, preserving their PIDs, four conversations and permissions. Six tools/nine approved skills and both read modes over 16 unchanged Wiki files are verified; 32 existing review inputs have verified private backups. Source and exact packaged Wiki focus each pass 13/13 (six files/two Chromium). No runtime/seal, DSH, model/GPU/audio or additional project transfer changes; full owner skill/write/installed-Agent parity remains open. [Portable evidence](../release/harness-existing-wiki-review-20261016.json); qualification **7fc068ee**, existing application **d300543c / 20261016-213718-135550f5**, all **24,613 sealed/1,102 compiled** inputs verify unchanged. Post-GUI checks retain the 32 original files, two intended Wiki profiles and shared prompt/memory/engine rows.

[Archived inspector status panels](CONTEXT-FLEET.md#archived-inspector-status-panels--october-16) now run in both MX reviews. Private unselected **20261016-213718-135550f5**, application **d300543c**, passes source/exact packaged **32/32 Node cases** (eleven files/four Chromium) plus **41 Python cases** each. All **24,613 sealed/1,102 compiled** inputs verify. Guarded idle-only updates retain four conversations, **408 verified backup files/32 cold and post-GUI protected inputs**, 12 shared prompts/19 captured records/17 existing pending entries and engine/settings/installed selections. Stable menu registration is revision four. Actual pilot archive Jobs/Plan/Goal, source excerpts and absence of false native recovery pass with zero GUI/HTTP errors and no new project/model/tool work. [Portable evidence](../release/harness-archive-status-review-20261016.json). Owner pilot feedback still gates bulk migration.

[Stable MX review opening](HARNESS-MX-FEEDBACK.md#stable-mx-review-launch-and-recovery--october-16) adds separately registered current-Harness/pilot menu entries, current private links and verified cold reopen through the existing lifecycle. Source and exact packaged focused qualification each pass 11 Node cases (four files/two Chromium) and 41 Python cases. Separate unselected tool **20261016-212908-9907b5b0 / f5751a33** verifies 24,612 sealed/1,102 compiled inputs. Both installed entries return valid private links with existing PIDs, four conversations, 32 protected inputs and shared data/selection unchanged; application remains **deea778d / 20261016-204440-a6f079ca**. No runtime GUI/native format change or real owner cold restart; physical menu/browser feedback remains. [Portable evidence](../release/harness-review-opener-20261016.json). Preserve the owner pilot and wait for feedback before bulk migration.

[Historical DSH reply branches](HARNESS-DSH-MIGRATION-PILOT.md#historical-reply-branches--october-16) now run in both existing MX reviews. Private unselected **20261016-204440-a6f079ca**, application **deea778d** / test qualification **34f43a99**, passes **303/303 source and exact packaged cases** across 65 files / 20 Chromium files, plus sixteen licence/private-boundary/notice checks each. Source-cut reconstruction retains then-current compactions/offloads/images and fixes native reply/Edit ordinals after import. Guarded idle-only adoption verifies **408 backup files / 32 cold and post-GUI protected inputs**, four conversations, 12 prompts, 19 captured records and 17 pending memory entries. Actual pilot read-only inspection exposes two archived children and source excerpts without new work. Configured 10 groups/431 models/10 pins and engine/settings/selected installation remain unchanged. [Portable evidence](../release/harness-dsh-branch-review-20261016.json). No further real projects, owner branch/model work, voice or later-OS rollout; pilot feedback remains required before bulk migration.

[Archived DSH child inspection — preceding checkpoint](CONTEXT-FLEET.md#archived-dsh-child-inspection--october-16) adds verified read-only families to the original Fleet and conversation shell. Source and exact packaged tests pass **294/294** across 62 files / 18 Chromium files, plus sixteen licence/private-boundary/notice Python checks each. Private unselected MX **20261016-202020-adced449**, application **4434b031**, verifies **24,607 sealed / 1,099 compiled** inputs. Nested children, source excerpts and child-only images retain parent/cut/archive scope without Pi jobs, replay or inferred provider usage. At that checkpoint both owner reviews stayed on the shared-companion build, with no restart, real project transfer or installed activation. [Portable evidence](../release/harness-dsh-family-review-20261016.json). That checkpoint’s imported-reply branching gap is addressed by the later source-cut qualification. MX first; later OS artifact adoption is unqualified.

[Shared companion consolidation](HARNESS-SHARED-PROFILES.md) adds cold prompt/memory transfer, exact source/target backups, explicit person mapping and one service of each kind per data root. Original prompt previews follow clean peer refreshes; dirty edits remain guarded. Private unselected MX **20261016-193501-a9131856**, application **0a1b7005**, passes 270/270 source and exact packaged cases (54 files/16 Chromium), plus 82 Python passes/one existing Windows-only skip each and the six-case explicit queue carryover focus. Both reviews now share **12 prompts/19 captured records**, with **16 previously admitted source records** explicitly carried into 17 pending items without new activity/inference. Four conversations, 389 verified backup files/32 protected inputs, original source data and target engine/settings verify. The processing-port conflict is resolved. Installed selection/Agent/DSH/GPU/audio remain unchanged. [Portable evidence](../release/harness-shared-profile-review-20261016.json).

[Cold native-profile relocation](HARNESS-DSH-MIGRATION-PILOT.md#relocation-between-cold-harness-profiles--october-16) now preserves complete native conversation families and verified source/target backups, rebinds managed attachment/archive references through the public Pi context hook, and prevents old-history memory recapture. It refuses conflicting IDs, live owners and unsupported state before publication. Source and exact packaged-target **237/237 Node cases** across thirty-nine files/ten Chromium files pass, plus 35 source Python/nineteen clean packaged exporter cases. Private unselected MX **20261016-190100-835d445c**, application **d00484d2**, verifies **24,594 sealed/1,093 compiled** inputs. Two running reviews/32 protected files, installed selection and canonical local changes remain unchanged. [Portable evidence](../release/harness-native-profile-review-20261016.json). Target configuration and prompt/memory companion ownership remain separate.

[Cold-profile project consolidation](HARNESS-DSH-MIGRATION-PILOT.md#multi-project-consolidation-into-a-cold-profile--october-16) adds multiple DSH projects to one existing native state at the same path, retaining native bytes/settings and source-matching Harness continuations. POSIX profile ownership is held by Node's actual descriptor; a durable journal fences startup across backup/adoption and supports explicit verified finish/rollback without replay. Source build/**169/169 Node cases** across twenty-eight files/eight Chromium files and **35 Python cases** pass, including actual process death, existing/native project continuation and original sidebar controls. Private unselected MX **20261016-182813-0b3cbf08**, application **39caf00c**, passes the same 169/169 packaged-target cases and nineteen clean-Python exporter cases; **24,586 sealed/1,087 compiled** inputs verify. A preceding seal admits two same-profile socket owners; the corrected seal admits one. Two current owners, 32 protected files and installed selection stay exact; no owner import/restart. [Portable evidence](../release/harness-dsh-batch-review-20261016.json). Two-profile native relocation, companion convergence and owner adoption remain separate.

[Source replacement and compaction migration](HARNESS-DSH-MIGRATION-PILOT.md#source-replacements-compaction-and-inherited-history--october-16) now reconstructs final ordered DSH message membership, including nested summary/prune replacements and inherited cuts, while retaining the original transcript and supplier compaction disclosures. Source build/**150/150 Node cases** across twenty-three files/seven Chromium files and **35 Python cases** pass. A preceding sealed Host reproduces stale overwritten input; the corrected real Host/cold restart/GUI preserve final context and inspectable originals without old tool replay. Private unselected MX **20261016-180145-0db955b0**, application **c3d45c47**, also passes 150/150 packaged-target cases and nineteen clean-Python exporter cases. All **24,574 sealed/1,078 compiled** inputs verify; two owner PIDs/roots, 32 protected files and installed selection stay unchanged. No additional import/restart occurs. [Portable evidence](../release/harness-dsh-source-surface-review-20261016.json). Consolidation, owner acceptance and wider formats remain.

[Reasoning and stored-image migration](HARNESS-DSH-MIGRATION-PILOT.md#reasoning-and-stored-images--october-16) adds verified deduplicated media, original GUI reasoning/gallery display and compact lazy Pi context resolution. Source build and **126/126** Node cases across twenty files/six Chromium files, plus **35 Python** cases, pass. Real Host/cold continuation preserves exact image bytes, omits opaque replay data, rejects text-only routes/foreign access and replays no old calls. Private unselected MX **20261016-174458-49f743c2**, application **6579f09c**, also passes the same 126/126 packaged-target cases and nineteen clean-Python exporter cases. All **24,570 sealed/1,075 compiled** entries verify; both owner PIDs/roots, 32 protected files and installed selection remain exact. No owner import/restart occurs. [Portable evidence](../release/harness-dsh-rich-history-review-20261016.json). Wider history conversion, consolidation and owner rollout remain.

[Multi-conversation project import](HARNESS-DSH-MIGRATION-PILOT.md#multi-conversation-projects--october-16) adds atomic zero-to-128-parent imports, independent native contexts/titles/explicit model routes, exact pin/archive membership and one shared source archive. Every parent/mapping validates before staging; zero-chat folders create no fake conversation. Export collection retains the 32 MiB/30,000-record bounds, rechecks cold cuts/activity and refuses conflicting child parents. Source **50/50 Node cases** (nine files/four Chromium) and **29 Python cases** pass; common contracts enter the existing three-OS workflow, with hosted results unqualified. Controlled preceding seal rejects the three-chat regression. Original GUI composer/sidebar and real Host/cold restart use authored fixtures; no owner import/model work occurs. Private unselected **20261016-170525-c772392c**, application **4a7ef0a8**, passes the same 50/50 staged-target Node cases and 13 clean-Python exporter cases. All **24,566 sealed/1,072 compiled** inputs verify. Both owner PIDs/roots, 32 protected files and installed selection remain exact; no extra owner project is imported. [Portable evidence](../release/harness-dsh-multichat-review-20261016.json). Rich content/history, larger cuts, multi-project consolidation, real-owner acceptance and later OSes remain open.

[Wider migration inventory](HARNESS-DSH-MIGRATION-PILOT.md#wider-project-inventory--october-16) reads 30 projects / 107 conversations: 20 multi-chat, nine single-chat, one empty. Only the existing pilot is a stable single-chat case without observed flags. Parent reads yield 95 stable complete cuts, nine changing cuts and three bounded partials; image/reasoning/edit/compaction/branch forms and 32 unscanned child references require coverage. Another 1,119 listed conversations are outside current projects and uninspected. No extra import/model work occurs. Prioritize multi-chat atomic membership, explicit content/history conversion and stable exports, retaining originals; owner pilot acceptance is pending. [Aggregate evidence](../release/harness-dsh-inventory-review-20261016.json) excludes names/paths/IDs/content.

[Memory gateway recovery](HARNESS-MEMORY-SETTINGS.md#memory-gateway-recovery--october-16) keeps local capture, cached recall and status available when a copied review configuration collides with an occupied processing port. Only processing is blocked; no port/default/pause change, foreign gateway adoption or automatic inference/replay occurs. Sanitized Harness status and existing Native guards explain the conflict. The existing private review engine is restored by exact installer identity with its configuration unchanged and a complete stopped-database backup. Application **8eaf167f** / unselected MX **20261016-162216-9765db35** passes source/sealed-target **28/28** Node cases across 18 files (12 Chromium), plus **64** source Python/offscreen Native cases. Both reviews retain four conversations, nineteen existing journal events, saved settings and 12 prompts each; 389 backup files/32 cold-start/28 post-browser persistent inputs verify. All **24,564 sealed/1,072 compiled** inputs verify. Main local gateway is available; pilot capture works with processing explicitly blocked by the shared port. [Portable record](../release/harness-memory-recovery-review-20261016.json). MX first; review gateway consolidation, existing banks and later platforms remain open.

[Plugin overview switches](HARNESS-PLUGINS.md#status-and-switches-on-the-overview--october-16) expose five real saved enable controls plus explicit built-in/per-connection/on-demand labels. Shared detail/overview owners preserve edits and keys, revision/unknown-outcome guards and original controls. Capture-off also pauses memory processing; capture-on does not resume it. Source build and **18/18 across 13 focused files** pass, including actual SDK/Chromium switching, unchanged keys/routes, saved-state reload, stale/lost-write fences and original workflow checks; sixteen licence/private-source/notice cases pass. Private unselected MX **20261016-134148-602cfa22**, application **adf7e719**, passes the same 18/18 staged cases, including Light/Dark thumb contrast and clean group text. All **24,563 sealed/1,072 compiled** inputs verify; two reviews retain four conversations, 12 prompts each and unchanged saved settings. Verified backups cover 389 files/32 cold-start/28 post-browser persistent inputs. [Portable evidence](../release/harness-plugin-switches-review-20261016.json). Existing owner flags are not changed by opening the page. MX only; full module unloading, voice and later OSes remain separate.

[Plugins and shared writing tools](HARNESS-PLUGINS.md) reorganizes only the owner-requested Plugins contents into searchable groups and single-feature details. Harness gains the full shared-service prompt/instruction editor; Native/Browser editors remain. Current DSH inventory and 12-prompt private copies distinguish actual active plugins, code support and owner setup. Review libraries stay isolated; no installed Agent parity or live synchronization is claimed. Source build/nine actual Chromium/Pi Host cases across nine files and sixteen licence/private-boundary/notice cases pass. Actual Native PromptClient peer parity is checked; the broader Qt improvement fixture is blocked by missing QtTest, not counted as passed. Private unselected MX **20261016-131315-4602664d** / application **dc7582bd** passes the same nine/nine staged cases; all **24,561 sealed/1,072 compiled** inputs verify. Both reviews retain four conversations, existing profiles/ports and 12-prompt copies; 389 backup files/32 cold-start/28 post-browser persistent inputs verify. Light/Dark visual QA and clean owner reconnects pass; original DSH/selection/GPU settings stay preserved. [Portable review](../release/harness-plugins-review-20261016.json). Voice/later platforms remain deferred.

[Running-turn branding](HARNESS-BRAND.md#running-turn-branding--october-16) replaces the whale/Deep diving with the shared Augmentor circle and Working, plus the welcome slogan and Context application glyph. Original layout, provider identities, plugin attribution and supplier licences remain. Source and exact sealed build each pass six actual Chromium/Pi Host cases across three files; sixteen licence/private-boundary/notice cases pass. Private unselected MX release **20261016-125125-c4472f8e**, application **fe184a9f**, verifies **24556 sealed/1,072 compiled** entries after browser QA. Both review instances update in place at their profile/port, with verified backups/fresh tokens and all four conversations preserved; 381 regular backup files, 32 cold-start and 28 post-reconnect protected inputs verify. One isolated CUA synthetic-typing Lexical warning is retained, not declared fixed; focused tests pass cleanly. Installed selection/DSH/GPU settings stay preserved; voice/later OS work remains deferred. [Portable evidence](../release/harness-branding-review-20261016.json).

[DSH project migration pilot](HARNESS-DSH-MIGRATION-PILOT.md) is ready in private unselected MX release **20261016-114926-035cf359**, application **48dfd15a**, importer **787c301a**. Source/staged runtime each pass **29/29** across seven focused files; **20** exporter/licence/private-boundary/notice cases pass. Actual staged Qwen verifies historical-decision/current-file continuation, cold recall, Stop and a scratch write/read/cold file check. Authored 140-tool history reproduces the old virtual-table crash and qualifies supported pinned scrolling/inspection. All **24,555 sealed / 1,072 compiled** entries verify after original-GUI owner QA. Complete private backup, 138-file restore and 109 project/seven source-log hash checks preserve originals; exact parent/family data stay local. The owner pilot has no verification prompts and starts Read Only. Existing reviews/selection/GPU configuration remain; bulk formats, attachments, historical Fleet/branch/context, memory/resources and later platforms stay open. [Portable evidence](../release/harness-dsh-migration-review-20261016.json).

The current configured-model MX review **20261016-105557-8890e8e5**, application **1dd0fc0c6d700c7d58e46a85357aa90f3dcce50f**, matches the read-only running DSH reference: **10 configured groups / 431 models**, **430 visible** after the saved hidden preference and **10 matching pins**. Source and staged-target each pass **28/28** across seven MX files; **16** notice/private-boundary cases pass. All **24,548 sealed / 1,069 compiled** entries verify after original-GUI QA. Private provider credentials/configuration stay local; DSH, GPU settings, older reviews and selected installation are unchanged. [Configured catalogue](HARNESS-CONFIGURED-MODELS.md) · [Portable review](../release/harness-configured-models-review-20261016.json).

[Configured model catalogue](HARNESS-CONFIGURED-MODELS.md) corrects the owner-reported built-in catalogue leak: main pickers now use configured/credential-ready providers, explicit model subsets, original names/order and a credentials-required label. Source build and 28 targeted MX cases pass; the running DSH reference is inspected privately, with owner-profile adoption staged separately. Voice and later platforms remain deferred.

The corrected private MX review **20261016-102350-38ccb6f8**, application/source **1f050f03410272611944158bb3dde9f4eccf79c9**, is now running separately. Source and exact-staged-target each pass **28/28** across seven focused files, two workers and unchanged deadlines; **16** notice/private-boundary cases pass. All **24,546 sealed / 1,069 compiled** inputs verify after browser QA. The original review and its conversation stay available; selected installation, model/speech placement and production dependencies are preserved. [Feedback guide](HARNESS-MX-FEEDBACK.md) · [Portable review](../release/harness-mx-picker-review-20261016.json).

[MX model-picker feedback](HARNESS-MX-FEEDBACK.md) restores top-first ordered pins, the MIT plugin curation page, correct model-selection results and an in-composer context meter. Source build and 28 targeted MX cases pass; artifact review is staged separately. Voice and later platforms are deferred under the owner’s narrowed priority.

[Browser test observations](HARNESS-BROWSER-TESTS.md) now use explicit scoped
read lifetimes, unique context IDs and bounded lifecycle receipts. An actual
opaque-iframe removal reproduces the preceding lost reply/ten-second timer; the
corrected read retires on actual session loss without replay. Seven focused
peer/Chromium/original-HTML cases pass. Generic actions keep unknown outcomes;
page errors/HTTP failures, original bounds/workers/assertions remain. No runtime,
GUI, app dependency or running owner changes. The original hosted failure's
precise cause remains unproven; broader source/artifact qualification follows.

[Current MX persona/metrics review](HARNESS-MX-REVIEW.md#shared-persona-and-response-metrics-review--october-16)
**20261016-083019-0c2b4855**, public artifact **f073d195** / application **ae951211**,
runs unselected with original GUI and shared instructions/response metrics.
Source/ordinary/exact sealed each pass **793/two existing optional skips**, 140
files/all 58 Harness Chromium files, two workers/unchanged bounds; nineteen licence/
private-source cases pass. Exact-sealed Qwen persona/context/prior read/Edit and
same-step native response metrics/cold reopen pass in separate synthetic profiles.
Initial owner QA creates zero sessions/events/model/tool/audio work; original
Light/Dark, transparent 2px expanded/collapsed/welcome marks, 36 General/48 Plugins
visible text rows, account/permission confirmation, memory pause/resume and cached
CPU recognition pass. Limited owner welcome/settings browser scope makes zero
external requests; no global/backend egress claim. All **24,540 sealed/1,069 compiled**,
3,430 public-source/37,629 regular dependency inputs and 834 GUI app/supplier sources
verify; production Node/dependencies/components remain exact. New empty installer-
owned memory engine/volume uses explicit off/backport; original default remains.
Existing private recognition 0.1.22 is reused; all 70 package inputs match its
qualified archive without copying private code/fixtures to public source/CI.
Fourteen seals/fifteen owners plus recognition, selection, 38 canonical/four private
changes and six config hashes stay preserved. Panel opening is queued, not owner
interaction; use the private chat link. Qwen online/Breeze prerequisite unmet, no
retry/tuning/eviction. Physical feedback, broader provider/provenance, full voice,
migration/distribution/later platforms remain open. No installed activation,
merge/public binary/DSH retirement. [Portable review](../release/harness-persona-metrics-review-20261016.json).
Hosted f073 SDK Linux/macOS pass, Windows cancelled; broader Debian Node retains
1,556 pass/one HTML-preview dependency-reload CDP `Runtime.evaluate` timeout/44
existing skips, with later native/package steps unreached. All three local relevant
cohorts passed that case; cause remains unproven. Next inspect iframe/session/
execution-context read lifetimes with lifecycle evidence, keeping limits and the
original failure log. No blanket CI acceptance is claimed.

[Pi response metrics](PI-RESPONSE-METRICS.md), implementation **582fb579**/tested
**ae951211**, registers read-only Native/Browser inspection through the public
SDK, preserving the public MIT DSH adapter's preview workflow and original
Trajectory GUI. Exact before-persistence parent/hash matching on selected native
ancestry prevents borrowing a different response's rate; client whole-step timing
and terminal same-response declared llama.cpp decode fields remain separate.
Payload opt-out, explicit worker grants, branch scope, unavailable states and
500-observation/4,096-native/5-response bounds remain explicit. Source/fresh
ordinary each pass **793/two existing skips**, 140 files/all 58 Harness Chromium
files, two workers/unchanged bounds; twelve new/26 combined focused cases and
nineteen licence/private-boundary cases pass. Initial collapsed-tree, incomplete
minimal-peer and external collision-error assertions are retained/corrected
without dropping assertions or relaxing gates. All 3,429 tracked/1,069 compiled/
37,629 regular dependency inputs verify; production Node/dependencies/components
and all 834 GUI app/supplier sources remain exact. Actual Qwen writes the paragraph
before its sole metrics tool, matches native source/preview with capture off,
reports distinct client/server values and cold reopens without replay. Thirteen
seals/fourteen review owners plus recognition, selection, 38 canonical/four private
changes and six config hashes remain preserved. Existing MX Edit review excludes
this and the persona increment; no new review/activation/merge/public binary.
Preceding 5b1f SDK Linux/macOS pass, Windows cancelled; Debian passes Node/setup/Qt
then refuses Office public exact-source/rebuild packaging. Earlier Codex branch
failure cause remains unproven; Windows jobs/native and macOS packaging failures
remain. Owner feedback, next review, provider/provenance breadth, full voice,
migration/distribution/later platforms stay open.
[Portable evidence](../release/harness-pi-response-metrics-qualification-20261016.json).

[Shared Pi persona](PI-INSTRUCTIONS.md), application **4f4812cc**, now binds the
approved common file through public SDK append/native custom snapshots. Exact
source/guard hashes, pre-message metadata fallback and native IDs survive cold
reopen and branches; legacy no-snapshot branches/workers retain their distinct
composition. Existing Context shows captured range/native-source links and
separate SDK/provider literal presence; no new UI, tool, permission or global
causal claim. Source/fresh ordinary each pass **781/two existing skips**, 138 files/
all 57 Harness Chromium files, two workers/unchanged bounds; 3,424 tracked/1,066
compiled/37,629 source dependency inputs verify, with exact ordinary compilation
and unchanged production dependencies/components. Twelve focused and nineteen
licence/private-boundary cases pass; old sealed control fails at missing persona.
Actual Qwen ordinary proof confirms exact persona source/presence in four requests,
prior native read and parent bytes/draft preservation, zero model requests during
Edit and zero additional tools after explicit typed replacement. GUI/app/supplier/
CSS source remains unchanged; generated Excel overlay paths/chunk names differ,
with strict new artifact freeze intact. Thirteen seals/fourteen review owners plus
recognition, selection, 38 canonical/four private changes and six config hashes
remain preserved. Existing MX Edit review does not include this increment; no new
review/activation/merge/public binary follows. Preceding 3aed SDK Linux/macOS pass,
Windows cancelled; Debian fails loaded Codex Browser branch selection, cause
unproven. Full provenance/optional metrics/embedded roles, owner feedback, speech,
migration/distribution and later platforms remain open. [Portable evidence](../release/harness-pi-instructions-qualification-20261016.json).

[Original-GUI sent-message Edit](HARNESS-MESSAGE-EDIT.md) at application **dfe855f3**
restores latest-human text/original file/image bytes into the existing composer of
one durable Pi child, awaiting Send; parent native history/tools/drafts remain.
Two supplier adaptations retain original icon/CSS; no redesign/parallel owner.
Source/fresh ordinary/exact sealed MX each pass **769/two existing skips**, 136
files/all 56 Harness Chromium files, two workers/unchanged limits. Real partial-
publication SIGKILL, corrupt acknowledgements/cold reopen and original normalized
images pass; the preceding sealed build fails at absent Edit as intended. Actual
Qwen ordinary proof inherits the prior read, makes no request during Edit and no
additional tool call on explicit typed replacement; parent bytes/draft stay exact.
New unselected **20261016-065534-c8cdf03c** passes original welcome/Light/Dark/2px
marks/settings/readiness QA, zero sessions/events/model/tool work/errors. Its own
fresh installer-owned memory engine/volume uses explicit off/backport; original
mode remains default. Existing CPU recognition 0.1.22 is reused unchanged. All
24,529 sealed/1,063 compiled entries verify; thirteen seals/fourteen review owners
plus recognition, selection, 38 canonical/four private changes and six config
hashes stay preserved. CI-only **a021d108** declares missing Debian `patch`;
eight installer cases pass locally, fresh hosted results pending. Previous Windows
jobs/macOS packaging failures remain unresolved. Qwen online/Breeze prerequisite
unmet; no retry/tuning/eviction. Physical MX feedback, full voice/migration/
distribution/later platforms remain open; no activation/merge/public binary.
[Portable evidence](../release/harness-message-edit-qualification-20261016.json).

[Qualified memory installation](HINDSIGHT-INSTALLATION.md#actual-installation-and-rollback-qualification--october-16)
at **60fa55f4**, private rollback metadata fix **d6361bd1**, passes source/fresh
ordinary **61 Python/31 memory Node** with unchanged b7 runtime/GUI and 25 source/
licence cases. Actual offline-cache Docker installation passes the full Pi/Qwen
scenario: 18 explicit-false memory requests, ten conversation requests/two authored
tools, both six-stage jobs at attempt zero/no failures, over 96 seconds/26,000
tokens remaining. Exact complete native catalogue (two banks/six documents/
fifteen facts/two pages), IDs/dates/content and journal survive deliberate restart,
stopped base/backport replacements and real archive restoration into a fresh
volume. The one-field rollback configuration assertion fails before/passes after;
actual 0600 backup manifest retains the exact old private config. All five test
engines are stopped; two source containers/one transfer container are removed.
Both 3,415-input source freezes/1,063 compiled/20,702 dependencies, public caches
and source overlays verify. Twelve seals/thirteen review owners plus recognition,
selection, canonical/private changes and six config hashes remain preserved.
Original engine stays default, MX review unchanged, Qwen online/Breeze prerequisite
unmet. Owner adoption, larger/uncached/provider/interruption boundaries, physical
feedback/full voice and migration/platform gates remain. No activation/merge/public
binary follows. [Portable evidence](../release/harness-hindsight-installation-20261016.json).

[Current guarded-memory MX review](HARNESS-MEMORY-SETTINGS.md#qualified-mx-review--october-16)
**20261016-050949-2145f2db**, application **b7e0afaa**, runs unselected with the
original DSH GUI, configured mode and independent guarded capture/processing
controls. Source/fresh ordinary/exact sealed target each pass **761/two existing
optional skips**, 134 files/all 55 Harness Chromium files; common memory/native
checks each pass **52 Python/31 Node**, with 25 source/licence cases. Both stale
state controls fail against preceding source. The full actual Pi/Hindsight/Qwen
proof passes ten conversation requests/two authored tools; all 18 memory requests
carry false, both six-stage jobs complete at attempt zero/no failures with over
93 seconds/25,000 tokens remaining. All proof actors/engine are terminal. The new
review uses its own empty profile/engine/volume and explicit memory-only off;
original mode stays default, existing CPU recognition 0.1.22 is reused unchanged.
Owner start/Light/Dark/logo/memory/recognition QA passes with zero sessions/events/
jobs/budgets; all 24,524 sealed entries/1,063 compiled inputs verify. Twelve seals/
thirteen review owners plus recognition, selection, 38 canonical/four original
private changes and six config hashes are preserved. Qwen is online; Breeze stays
failed below its GPU prerequisite, without tuning/retry. Physical MX feedback,
production install/existing-bank adoption, full voice/distribution, remaining
plugin/Home/Office/migration and later OS gates remain open. No installed update,
merge or public binary follows. [Portable evidence](../release/harness-memory-settings-review-20261016.json).

[Explicit memory-only mode](PI-MEMORY-LIVE.md#current-explicit-mode-qualification--october-16)
now passes the unchanged **full actual Pi/Hindsight/Qwen scenario**, application
**2b751081** / external driver **9a6a7fcf**, runtime **a8f49ced**. All 18 observed
memory requests carry the explicit off flag and finish; source dates/IDs/scopes,
chat/voice/server/GPU settings and all 120-second/65,536-token/45-second/4,096-output
limits stay intact. Seed/correction, scoped recall, exact historical branch, cold
restart, pause and outage/recovery pass: ten conversation requests/two authored
tools, no replay; jobs complete six stages each at attempt zero/no failures, with
101.36/96.77 seconds and 37,491/28,115 tokens remaining. Source/fresh ordinary pass
**44 Python/31 Node**, unchanged existing bounds/workers/no skips; 3,401 tracked/
1,060 compiled/20,702 dependency inputs and external driver/cache/overlay verify.
All owned actors/engine join; original engine remains **default**, current MX
review/recognition/selection and prior states are preserved. Default failures stay
retained; no production choice or update is adopted. Visible owner-review mode,
backport installation/existing-bank adoption, broader load/semantics, voice/full
migration/platform gates remain. [Portable result](../release/harness-pi-memory-explicit-mode-qualification-20261016.json).

[Memory-page qualification](PI-MEMORY-LIVE.md#current-page-and-outage-results--october-16)
backports three public MIT hunks from upstream **022583d4** into a separately
verified read-only engine overlay. Page refresh uses the configured two iterations;
concise page policy three preserves existing IDs/content until normal refresh.
Source/fresh ordinary pass **43 Python / 31 Node** plus 12 source/licence cases,
without changed existing bounds/workers/skips. All **3,400 tracked / 1,060 compiled /
20,702 dependency inputs** remain unchanged after live use. At **a8f49ced**, actual
default-Qwen seed/correction, scoped fresh recall, exact historical branch, cold
restart and pause pass; its premature outage read fails. The unchanged-runtime
**03fb7039** rerun hits the correction deadline, so full default timing remains
unqualified. External **50c8f2af** separately passes actual outage chat/recovery:
one Qwen request, exactly one human/assistant source pair, zero tools/memory
inference/replay, all actors/engine terminal. This focused pass does not close the
full scenario. Original engine health, eleven seals/twelve reviews plus recognition,
selection, prior changes/configuration and GUI remain preserved. New review and
production adoption, broader load/semantics, full voice/migration/platform gates
remain open. [Portable results](../release/harness-pi-memory-page-qualification-20261016.json).

[Memory gateway settlement](PI-MEMORY-LIVE.md) corrects a live sequential-stage
race: successful HTTP confirmation previously preceded upstream/budget/guard
cleanup, allowing the next Hindsight request to receive a spurious 429. The new
real-HTTP held-settlement case fails before the fix. Confirmation now follows
joined cleanup and durable settlement; true overlap stays refused and failed
settlement cannot strand the guard. The initial actual Pi/Hindsight/default-Qwen
proof is retained failed at consolidation phase three, with all owned actors
terminal and original services unchanged. New opt-in isolated engine/Host proof
uses synthetic banks and offline public cache only. Status also now observes
processing before read-only journal access, fixing a separately reproduced writer/
budget lock inversion. At **934a280e**, source/fresh ordinary each pass **41 Python /
30 Node**, unchanged bounds/workers/no skips; 12 source/licence boundary cases pass.
All 3,395 tracked/1,060 compiled/20,702 dependency inputs verify unchanged. The
third default-mode live proof completes all six seed stages/six model calls with
zero call failures, but **fails page semantics**: Reflect uses one forced iteration
and zero retrieval tools, despite correct extracted claims. Later recall/branch/
restart/pause/outage scenarios are not reached. No limits/settings/retries change;
all owned actors/engine join, original engine health, eleven seals/twelve reviews
plus recognition, selection and prior changes/configurations are preserved. Page
evidence, physical voice, adoption and full migration/platform gates remain open.
[Portable result](../release/harness-pi-memory-settlement-20261016.json).

[Current MX microphone review](HARNESS-MX-REVIEW.md#original-dsh-microphone-review--october-16)
**20261016-022659-869fe1e8** is running, unselected: public artifact **9ecc45ba**,
application **159c99f2**, external test driver **c2e47982**. Source/ordinary/final
sealed target each pass **748/two existing optional skips**, 129 files/all 54
Harness Chromium files, unchanged workers/bounds. The original DSH microphone/
waveform/Stop/Cancel/device picker and editable draft now have a separate private
**0.1.22** recognition service with the existing offline CPU model. Both themes/
2px marks/settings, cache readiness and fresh zero-session owner QA pass; full
24,507-entry seal/1,060 compiled inputs, 625 suppliers and 70 private component
inputs verify. Initial staged three fixture-location failures remain; corrected
four-case source/ordinary/sealed and full sealed follow-up pass without patching
the artifact. Eleven seals/twelve review owners plus the separate recognition
owner, selection, 38 canonical/four original private changes and six config hashes
remain preserved. Qwen is online; Breeze remains failed and is not retried/tuned.
Physical MX feedback, full voice, shared distribution/pin/adoption, remaining
workflows/migration and later OS releases remain open.
[Portable review](../release/harness-dictation-review-20261016.json).

[Sealed voice-fixture correction](HARNESS-DICTATION.md#sealed-artifact-fixture-correction)
keeps runtime **159c99f2** and the sealed microphone artifact unchanged. The
first staged cohort retains 745 pass/three fixture-location failures/two existing
optional skips. Its driver now takes public synthetic fixtures from the test
source and actual application/native/worker modules from the selected artifact.
All four surface cases pass against source/ordinary/exact-sealed; full corrected
staged qualification remains next. Shared dictation CI adds 14 common cases on
Linux/macOS/Windows; hosted results are separate. No bounds/workers/skips change.

[Original DSH microphone](HARNESS-DICTATION.md) now reuses ten verbatim MIT
inputs for recording/waveform/Stop/Cancel/device selection and editable drafts.
Trusted Pi recognition owns credentials, bounded acknowledged PCM and scoped
cleanup; it starts no conversational owner and never sends a prompt or TTS.
At **159c99f2**, source/fresh ordinary each pass 748 plus two existing optional
skips across 129 files/all 54 Harness Chromium files, unchanged workers/bounds;
3,389 tracked/1,060 compiled inputs match and 22 packaging/private-boundary cases
pass. Exact public transport/private packed 0.1.22 also recognizes 25/25 synthetic
words offline, with no TTS/LLM request and joined exit. Private source stays out of
public app/tests/CI. Shared 0.1.19 pins, existing review and installed/services stay
unchanged. Initial failures remain; isolated MX review, physical audio and full
migration remain open.

[Audio processor cleanup and POSIX qualification](PI-VOICE.md#audio-processor-lifecycle-and-hosted-posix-qualification--october-16-2026)
now fixes missing-tool backpressure, buffered PCM cancellation and joined owned
process/input cleanup in private companion **0.1.21/component 2d25ba0**. Source/
fresh ordinary each pass 64 Node cases plus three existing Windows-only skips,
15 Python and four packed Pi cases, with pinned DSH lifecycle/install/remove,
90 tracked/66 archive inputs and two expected-failing real-processor controls.
Hosted **38822272331** passes Linux x64/macOS ARM64 full suites using pinned
CI-only FFmpeg 7.1.5 source builds. Windows remains at its processor prerequisite;
overall workflow failure is retained. Private code/tool artifacts stay outside
public app/tests/CI; shared 0.1.19 pins, GUI, current MX review and services stay
unchanged. Physical audio, distribution/adoption and full migration remain open.
[Portable acceptance](../release/harness-pi-audio-processor-qualification.json).

[Hosted component diagnosis](PI-VOICE.md#companion-package-acceptance--october-16-2026)
retains private run 38819354223's four job-limit cancellations before tempo/pitch
completion. Local CI-environment checks pass; the hosted cause is unproven.
Follow-up f0b61c15/run 38820874680 fails the explicit working-FFmpeg-on-PATH
gate on all four jobs. Provision/record that test dependency, Linux first, then
requalify the unchanged full suite. No hosted Pi/platform pass is claimed. App Validate
38817253540 also stops at the existing Office public source/rebuild packaging gate.
Local candidate evidence, current review/pins/services and GUI remain unchanged.

[Original DSH web microphone](PI-VOICE.md#original-dsh-web-microphone--october-16-2026)
was found in the complete pinned public snapshot: the optional MIT 0.2.1-alpha.2
plugin supplies the original microphone/toolbar/waveform/device picker and inserts
editable drafts, with no automatic Send or speech playback. Reuse that original
UI for the remaining web entry point while retaining the existing CPU ASR service;
SenseVoice installation is not part of UI reuse. This is a read-only audit, with
615 existing supplier records/20 recorded body adaptations reverified and no new
source selected. [Portable audit](../release/harness-original-web-voice-audit-20261016.json).

[Private Pi speech candidate](PI-VOICE.md#companion-package-acceptance--october-16-2026)
**0.1.21/component add6fffb** now passes actual application acceptance in the
speech repository's [draft PR #5](https://github.com/ManoloRemiddi/resonant-voice/pull/5).
Source/fresh ordinary each pass 61 Node cases plus three existing Windows-only
skips, 15 Python cases and four packed-companion Pi Host/Native/Browser cases.
Pinned legacy DSH lifecycle and disposable archive install/remove pass; a
revocation-removal control fails as intended. Final external application inputs
stay unchanged. Private code/fixtures/archive stay outside public app/tests/CI;
provider/ASR/PCM/devices are synthetic. Shared 0.1.19 pins, original GUI, MX review,
installed/services and GPU/model settings are unchanged. Hosted component results,
distribution/pin/adoption, physical speech and full migration remain open.
[Portable acceptance record](../release/harness-pi-voice-companion-qualification.json).

[Native and Browser Pi voice controls](PI-VOICE.md#native-and-browser-controls--october-16-2026)
now reuse the existing orb, gesture/audio engine and private Pi owner. Final ASR
submissions carry explicit spoken mode; native Send remains typed and Browser
corrections steer the same SDK turn. Opening IDs fence automatic close across
actors, and cleanup joins cold SDK loading, queued ticket retirement and workers.
Original Harness GUI/suppliers and existing reviews/installed/services remain
unchanged. The separate Harness voice plugin, real compatible companion/pin,
physical ASR/TTS, installed adoption and later OS gates remain required.
At **4cb16513**, source/fresh ordinary each pass **733/two existing optional
skips/zero failures**, **126 files/all 53 Harness Chromium files**, unchanged
workers/bounds. Both native/controller/maintenance sets pass **146/146**. All
**1,057 compiled/3,366 tracked inputs** match at freeze; the two isolated
safeguard-removal controls fail as intended and 22 packaging/private-source cases
pass. Supplier/GUI source and dependency pins remain unchanged. The initial
candidate, failed feedback control and hosted/fixture failures are retained.
[Portable qualification](../release/harness-pi-voice-surfaces-qualification.json).

[Pi spoken/typed input](PI-VOICE.md#spoken-and-typed-input--october-15-2026)
now carries explicit admitted mode through the durable queue, actual SDK delivery,
request-only response style, transcript capture and native managed-memory briefs.
Typed edits get fresh typed receipts; restart does not reopen speech or replay
unknown input. Unadmitted extension follow-ups cannot inherit human speech mode.
Memory recall origin remains distinct from a later typed correction's style.
The original GUI, current MX review and installed/services remain unchanged.
Pi surface controls, compatible real companion and physical speech remain pending.
At **cc6bbac5**, source/fresh ordinary each pass **712/two existing optional
skips/zero failures**, **123 files/all 53 Harness Chromium files**, unchanged
workers/bounds. All **1,057 compiled/3,361 tracked inputs** match at freeze; focus
83/83 (16 actual Host cases), real native branch/cold mode, 22 packaging/private
boundary cases and two expected-failing isolated controls qualify. The pinned
supplier/GUI source and dependencies remain unchanged. Earlier setup/projection/
Qt failures and pending hosted/platform/installed gates are retained.
[Portable qualification](../release/harness-pi-input-mode-qualification.json).

[Current MX export/Context review](HARNESS-MX-REVIEW.md#export-and-live-context-review--october-15)
**20261015-211446-7474ddb2** runs public **681a858/application 8c159cb7**, unselected.
It includes the original DSH session-download menu/dialog and `/export`, late
Context arrival correction, original skill/Permission/Trajectory controls,
large-JSON inspection and themed Augmentor marks. Source/fresh ordinary/sealed
target each pass **654/two existing optional skips/zero failures**, **116 files/all
53 Harness Chromium files**, unchanged workers/bounds. All **24,468 sealed entries,
1,045 compiled/820 Harness source files** verify; dependencies/Node/components stay
unchanged and 911 notice files retain the 615 GUI supplier inputs. Three exact-sealed
GUI cases and isolated actual-Qwen plan/read/mode-off/cold-history proof pass.
Initial owner QA has zero sessions/turns/drafts/logins; ten sealed inventories/eleven
review owners, selection and model/service settings verify preserved. Physical MX
feedback/adoption, live voice, full migration and later OS artifacts remain open.
Hosted Linux/macOS SDK passes; Windows has two prompt-settlement timeouts before
export is reached, with cause unproven. [Portable review evidence](../release/harness-export-context-review-20261015.json).


[Platform voice fixture correction](PI-VOICE.md#platform-fixture-correction--october-15-2026)
at **760dd242** keeps runtime **999c1f5f** unchanged and fixes canonical temporary
path expectations plus atomic private Windows test-directory creation. Linux
passes all 37 matching cases. Run 38804829700 retained macOS 36/37 (all Host cases
passed) and Windows 24/37 (Host setup refused insecure pre-created directories).
Corrected hosted behavior and the separate Windows export settlement remain
unqualified; no deadlines/skips/guards, services or installed artifacts change.

[Pi Host speech ownership](PI-VOICE.md#host-ownership-and-joined-close--october-15-2026)
at **83d32ea7** binds the existing durable human queue/public SDK owner to scoped
speech, Stop, orphan disconnect and joined setup/delivery shutdown. The 68-case
focused set passes with synthetic speech, including 12 actual Host cases. Final
**999c1f5f** source/fresh ordinary each pass **700/two optional skips/zero failures**,
122 files/all 53 Harness Chromium files; 1,051 compiled/3,356 tracked inputs match.
A real delayed-own-notification control proves the original Permission dialog
correction; new peer revisions still invalidate stale choices. Older
fixture and ES2023 check failures are retained. Pi surface voice capability,
spoken memory mode, compatible companion and actual ASR/TTS remain pending;
current MX review, GUI and installed/services are unchanged.
[Portable evidence](../release/harness-pi-voice-host-qualification.json).

[Pi voice bridge foundation](PI-VOICE.md#passive-bridge-foundation--october-15-2026)
at **ecab71a4** reuses the public scoped transport and passively observes live
Pi SDK assistant text. The 19 focused cases pass, including actual Pi 1.1.0
and existing Codex Native/Browser paths with synthetic speech. Pi Host/surface
wiring, truthful voice memory mode, a separately qualified companion and actual
ASR/TTS remain required. The GUI, current MX review and installed/services stay
unchanged. [Portable evidence](../release/harness-pi-voice-foundation-qualification.json).

[Original session download workflow](AUGMENTOR-HARNESS.md#original-session-download-workflow--october-15)
at **49e23de4/application 8c159cb7** restores the original MIT DSH More menu,
download modal/controller and `/export` on Pi originals, verified children,
retained diagnostics and authorized declared uploads. One-use grants, bounded
leases, joined cleanup and preserved unknown scratch retain private boundaries.
Source/fresh ordinary each pass **654/two existing optional skips/zero failures**,
**116 files/all 53 Harness Chromium files**, unchanged workers/bounds; all **1,045
compiled/3,348 tracked** inputs match. Focus 51/51, original Light/Dark browser ZIP
proof, two failing isolated guard-removal controls and 18 notice/packaging/boundary
cases pass. The 615 GUI inputs include seven new verbatim MIT files; prior 608,
dependencies, nine sealed inventories/ten owners, selection and settings verify
preserved. [Portable evidence/roster](../release/harness-session-export-qualification.json).
That source checkpoint now has the separate sealed MX review above. The preceding
20261015-192847-cfb956a7 review remains application 1b467d3 unchanged; physical/
installed/platform and full migration gates remain open. Foundation-only notes below are
historical where they list this source workflow as absent.


[Session-export archive foundation](AUGMENTOR-HARNESS.md#session-export-archive-foundation--october-15)
adds an immutable, verified snapshot API and a selected MIT DSH bounded ZIP
producer, with private cleanup and joined compression/cancellation. At **46ad4a9**,
source/fresh ordinary each pass **615/two existing optional skips/zero failures**,
111 files/all 52 Harness Chromium files, unchanged workers/bounds. All **1,039
compiled/3,333 tracked** inputs match; 20 focused and 18 notice/packaging/boundary
cases pass. Final guard-removal controls fail as intended. Existing GUI/agent code,
608 GUI supplier inputs, dependencies, nine sealed inventories/ten reviews,
selection and model/service settings verify preserved. [Portable evidence](../release/harness-export-snapshot-qualification.json).
This is a foundation only: Host session/attachment selection, download authority,
crash/busy ownership and original GUI/command wiring remain required. `/export`
is still unavailable; no owner data/artifact or installed selection is changed.

[Live Raw Context arrival](DSH-GUI-ON-PI.md#live-raw-context-arrival--october-15)
now watches the selected request's independently delivered provenance identity.
A retained actual-Pi/original-GUI control delivers both real provenance frames
later and reproduces missing coverage. Separate read lifetimes accept arrival
without rereading the unchanged request; older success/errors remain retired
across selection/conversation changes. There is no new layout, supplier change,
SDK owner, model work or stored format. At **47dc3de**, source/fresh ordinary each
pass **595/two existing optional skips/zero failures**, 110 files/all 52 Harness
Chromium files, unchanged workers/bounds. All 1,031 compiled/3,327 tracked inputs
match; focus 9/9, final original-GUI capture and 18 notice/packaging/boundary cases
pass. Supplier/dependencies, nine sealed inventories/ten review owners, selection
and model/service settings verify preserved. Generated spreadsheet comment paths/
chunk identities differ from the prior build, with normalized code equal. Current
MX review 20261015-192847-cfb956a7 remains application 1b467d3 without this source
correction. Installed/physical/full migration gates remain open.
[Portable qualification](../release/harness-context-live-arrival-qualification.json).

[Current MX Context review](HARNESS-MX-REVIEW.md#managed-context-review--october-15)
**20261015-192847-cfb956a7** runs public **a0db6ea/application 1b467d3**, unselected.
It includes managed skill links in original Raw Pi Context and the large-JSON
viewer correction, alongside the original DSH skill/Permission/Trajectory UI and
themed Augmentor marks. Source/fresh ordinary/sealed target each pass **594/two
existing optional skips/zero failures**, 109 files/all 51 Harness Chromium files.
All **24,440 sealed entries/1,031 compiled/812 Harness source files** verify;
151 production npm instances, Node, components and 608 supplier inputs stay unchanged.
Exact-sealed Light/Dark skill/Context/large-request checks and isolated actual-Qwen
plan/cold-history proof pass. Initial owner QA has zero sessions/turns/drafts/logins;
nine sealed inventories/ten review owners, selection, canonical changes and model/
service settings verify preserved. Physical MX feedback, installed adoption, live
arrival/long-history Context inspection, complete causal provenance, remaining
plugin/memory/speech workflows and full migration/platform gates remain open.
[Portable review evidence](../release/harness-managed-context-review-20261015.json).

[Managed skill Context links](DSH-GUI-ON-PI.md#managed-skill-links-in-request-context--october-15)
at **1b467d3** qualify optional delivered-message fingerprints, unique native
projection references and exact SDK/literal provider user-field comparisons.
The original large-JSON viewer crash is reproduced and its required copy face
bound without supplier/CSS changes. Source/fresh ordinary each pass **594/two
existing optional skips/zero failures**, **109 files/all 51 Harness Chromium
files**, unchanged workers/bounds. All **1,031 compiled/3,324 tracked** inputs
match; focused 49/49, runtime/inspection 86/86 and separate final Light/Dark raw
Context checks pass. All 608 supplier records/bodies, dependencies, eight sealed
inventories/nine review processes, selection/settings and canonical changes verify
preserved. That source-only checkpoint now has the separately sealed Context
review above; the older 9d9ac56 review remains available unchanged.
Full causal provenance, skill analytics, plugin/memory/speech workflows, physical
MX feedback and complete migration/platform gates remain open. [Portable evidence](../release/harness-managed-skill-context-qualification.json).


[Current MX skill review](HARNESS-MX-REVIEW.md#skill-controls-review--october-15)
**20261015-180926-4e7b027e** runs public **4eede33/application 9d9ac56**, unselected,
with the original DSH skill menu/editable links/current-source preview and both
Permission controls. Source/ordinary/sealed target each pass **541/two optional
skips/zero failures**, 102 files/all 51 Harness Chromium files. All **24,431 sealed
entries/1,025 compiled/812 Harness source files** verify; supplier selection is 608.
Exact-sealed authored skill GUI and actual-Qwen plan/cold-history proof pass;
initial owner Light/Dark/logo/Permission/account QA has zero sessions/logins/drafts.
Eight sealed inventories/nine review owners, selection and model/service settings
verify preserved. Linux/macOS SDK pass at 4eede33; Windows is unqualified at the
recorded snapshot. Physical MX feedback, guarded adoption, full provenance/plugin/
migration, speech and other OS artifacts remain open. [Portable record](../release/harness-skill-review-20261015.json).

[Original skill controls and source fingerprints](DSH-GUI-ON-PI.md#original-skill-controls-and-source-fingerprints--october-15)
at **9d9ac56** qualify the unchanged MIT DSH menu/editable references/current-file
preview on the existing Pi owner. Source/fresh ordinary each pass **541/two
existing optional skips/zero failures**, 102 files/all 51 Harness Chromium files,
unchanged workers/bounds; 66 focused and 56 lifecycle cases pass. All 1,025
compiled/3,315 tracked inputs match; 608 supplier hashes, prior 601/CSS/notices and
dependencies verify. Initial source/copy steering diagnostic and malformed-input
failures remain retained; their original assertions pass after the correction.
Seven sealed inventories/eight review processes, selection/settings and canonical
changes verify preserved. That source checkpoint did not update the prior MX
Permission review; the new skill review above now includes it. Full causal/
resource/plugin/migration, live speech,
physical MX and platform/installed gates remain open. [Portable evidence](../release/harness-skill-qualification.json).


[Current MX Permission review](HARNESS-MX-REVIEW.md#permission-controls-review--october-15)
**20261015-163114-00e4ca65** runs public **c026963/application 7115883**, unselected,
with both original Permission bindings. Source/ordinary/sealed target each pass
**511/two optional skips/zero failures**, 98 files/all 50 Harness Chromium files.
All 24,418 sealed entries/1,022 compiled files verify. Exact-sealed Qwen proof
passes three requests/two tools and cold history; all five actors stop. Initial
owner Light/Dark/logo/Permission/account QA has zero sessions/logins/drafts.
Seven sealed builds/eight review owners, selection and service settings verify;
Linux/macOS SDK pass, Windows remains unqualified. Physical MX feedback, guarded
adoption, speech, other OS artifacts and full migration remain open.
[Portable record](../release/harness-permission-review-20261015.json).

[Original current-chat Permission controls](DSH-GUI-ON-PI.md#original-current-chat-permission-controls--october-15)
now bind the MIT DSH composer selector and slash popup to revisioned, atomic Pi
conversation policy. Read Only, Ask before actions and Full access affect future
authorization checks; pending approved changes are rechecked, accepted jobs keep
their grants, and historical branches inherit the selected message's policy.
Seven pure/eighteen actual Host/sixteen common GUI cases and five original-GUI
cases pass **46/46**. Controlled old-API, absent-chip and removed-guard failures
are retained. Supplier selection is **601** (two new verbatim files, prior 599
unchanged); no dependency or second SDK owner is added. At **454b555**, source/fresh ordinary each pass **511/two existing optional
skips/zero failures**, **98 files/all 50 Harness Chromium files**. All 1,022
compiled/3,300 tracked inputs match; eleven packaging/boundary cases and real
publication checks pass. Six sealed builds/seven reviews, selection and service
settings verify preserved. [Portable evidence](../release/harness-session-permission-qualification.json).
Fresh review, current-head hosted/physical acceptance, installed adoption and full
migration remain open. Existing review/installed builds remain unchanged. The preceding Permission-default record
below is historical where it lists current-chat controls as missing.

[Original Permission default row](DSH-GUI-ON-PI.md#original-permission-default-row--october-15)
restores the MIT DSH General setting and Full access confirmation for future chats.
It preserves current conversation policies and commits settings before changing
accepted memory/revision. The actual failed-write and missing-row controls fail
before; focused 29/29 passes after, with narrow/wide Light/Dark rendering and no
inference. Six verbatim MIT inputs bring the supplier selection to 599; no DSH
backend is loaded. At **5a7024e**, source/fresh ordinary each pass **469/two
optional skips/zero failures**, 94 files/all 49 Harness Chromium files, unchanged
workers/bounds. All 1,019 compiled/3,290 tracked inputs match; eleven packaging/
boundary cases pass. Six sealed builds/seven reviews, selection, canonical changes
and service settings verify preserved. Current-session `/permission`, new-head
hosted and installed/physical acceptance remain open; this row is source-only.
[Portable evidence](../release/harness-permission-default-qualification.json).

[Fresh drafts / cold-history MX review](HARNESS-MX-REVIEW.md#drafts-and-cold-history-review--october-15)
**20261015-144829-1de182ad** runs public 6ef121d/runtime 6bc2b0d, unselected,
with scoped question drafts and exact cold-title loading in the original GUI.
Source/ordinary/sealed-target each pass **450/two optional skips/zero failures**,
91 files/all 48 Harness Chromium files, unchanged workers/bounds. All **24,400
entries/1,019 compiled files** verify after original Light/Dark/account QA with
zero owner-profile sessions/inference/tools/logins/drafts. A separate actual-Qwen
sealed-target flow passes full plan/read/mode-off/cold reopening: three requests/
two tools, exact history, unchanged read-only file/catalog/output and all five
proof actors terminal. Prior five artifacts/six owners, selection and settings
verify preserved. Physical MX/installed/Windows/speech/Office/full migration gates
remain open. [Portable record](../release/harness-draft-title-review-20261015.json).

[Cold title / local-Qwen qualification](PI-PLAN-MODE.md#cold-owner-titles-and-actual-manual-compaction--october-15)
at **24b53b9** (runtime **6bc2b0d**) passes source/fresh ordinary **450/two
optional skips/zero failures each**, 91 files/all 48 Harness Chromium files, two
workers and unchanged bounds. Focused 28/28, actual SDK manual compaction and
eleven packaging/boundary cases pass. The original GUI / actual local-Qwen proof
reads once, presents a full plan, concludes Request changes without approval,
turns mode off and reopens the saved plan with exact native/display history and
no extra inference: three provider requests/two tools. A public optional Linux
command repeats that isolated flow; its five help/refusal checks join shared CI.
The initial 90-file Browser work-document failure and controlled before/after
remain retained. All 1,019 compiled/3,277 tracked files match the fresh copy;
593 supplier sources/CSS and dependencies remain unchanged. Generated spreadsheet
paths/chunk identities differ from the prior build, with normalized content equal.
Five sealed inventories, six review processes, selection and canonical changes
verify. Qwen was restored through the existing manager with saved settings intact;
Breeze startup failed and its failed attempt is terminal. The existing bd03b15
review/installed selection stay unchanged. Prior 9b23644 hosted SDK passes Linux/
macOS and fails Windows mode checks; new-head/platform/live speech/Office/full
migration gates remain open. [Portable evidence](../release/harness-plan-native-title-qualification.json).

[Conversation-scoped question drafts](PI-QUESTIONS.md#conversation-scoped-saved-question-drafts--october-15)
at **df5aa20** use the original persisted store's conversation scope. The exact
lost-note control fails before; independent reload/pages/selections and settled
cleanup pass after, with no answer/inference replay. Source/fresh ordinary each
pass **439/two optional skips/zero failures**, 89 files/all 48 Harness Chromium
files, unchanged bounds; focused 46/46 and eleven packaging/boundary cases pass.
All 1,019 compiled/3,274 tracked files match; runtime bd03b15, dependencies,
593 supplier inputs and CSS remain unchanged. Five sealed inventories, six review
processes, selection/canonical changes and Qwen verify. This is source-only.
Prior 0b39dd6 SDK passes Linux/macOS; Windows companion startup now works but six
mode failures/two timeouts and broader installed/platform/migration gates remain.
[Portable evidence](../release/harness-question-draft-qualification.json).

[Separate plan-mode MX review](HARNESS-MX-REVIEW.md#separate-plan-mode-review--october-15)
**20261015-130013-ae5dfe06** now runs public d7e6318/runtime bd03b15, unselected.
Source/ordinary/sealed-target each pass **419/two optional skips/zero failures**,
86 files/all 47 Harness Chromium files, unchanged bounds, plus five wait cases
each. All **24,395 entries/1,019 compiled files** verify after initial original
Light/Dark/account QA with zero sessions/inference/tools/logins/drafts. Prior
reviews/selection/services remain preserved. Hosted Linux/macOS pass; Windows
fails companion preparation and awaits the locked Qt test-setup correction.
Physical/live/platform/Office/distribution/full migration gates remain open.
[Portable record](../release/harness-plan-mode-review-20261015.json).

[Original plan mode on Pi](PI-PLAN-MODE.md) at **bd03b15** preserves the MIT chip,
`/plan`, persistent advisory state and full reviewed exits on the existing SDK
owner. Source/fresh ordinary each pass **419/two optional skips/zero failures**,
86 files/all 47 Harness Chromium files, two workers and unchanged bounds, plus
five interaction-wait cases each and 24 packaging/boundary/shared-dialog checks.
All 1,019 compiled/3,268 tracked inputs match; production dependencies and the
prior 591 supplier rows remain unchanged, with two new verbatim MIT chip inputs.
Approval keeps permissions; Request changes ends the turn/disarms auto-goal
continuation, preserving its objective. Reviews wait while connected; action
approval deadlines remain. All four sealed reviews, five processes, selection,
canonical changes and Qwen catalog verify. The preceding review retains
ea3775b; new-head hosted, live/physical/installed/platform/full migration gates
remain open. [Portable evidence](../release/harness-plan-mode-qualification.json).

[Source-built Office engine](HARNESS-OFFICE-PREVIEWS.md#fresh-thinlto-engine-build--october-15)
now completes compile/package, **exit 0/no OOM**, below the unchanged **8 GiB**
cap (**6,951,043,072-byte** peak). The tested private candidate builder and paired
original-provider probe preserve six authored Office formats, input/cache/font
contracts and identical text/pages/**ten pages of pixels at 96 DPI**. Both entry
and engine have explicit experimental identities; 32 MPL entry sources and the
resource profile remain supplied. Six direct refusal checks plus nine packaging/
two source-boundary cases pass. The default engine/public gate, installed and
owner-review artifacts remain unchanged. Representative documents/fonts,
performance/security, source/notice distribution, GUI candidate integration,
physical/platform and full migration acceptance remain open.
[Portable evidence](../release/office-rebuild/thin-engine-qualification.json).

[Fresh MX review](HARNESS-MX-REVIEW.md#current-separate-review--october-15)
**20261015-103820-b0d02caa** is an unselected browser owner on public f0d241a /
tested runtime ea3775b. Source/ordinary/sealed-target each pass **401/two optional
skips/zero failures**, 83 files/all 46 Harness Chromium files and unchanged bounds.
All **24,381 entries** verify after owner startup and real Light/Dark/account QA;
1,013 compiled files and 151 production npm instances match. Refreshed supplier
notices plus an explicit matching sealed Node-notice source give 909 notice files;
seven notice guards and eleven packaging/boundary cases pass. Initial owner QA
has no sessions, inference, tools, logins or drafts; its fresh read-only/keyless
profile retains the earlier Qwen declaration. c0c783a SDK passes all three OSs.
The browser opening is queued, not proof of owner interaction. Selection, four
previous reviews/drafts and model/speech/GPU settings remain preserved. Physical/
live/Office/distribution/full migration gates remain open.
[Portable record](../release/harness-mx-review-refresh-20261015.json).

[Catalog refresh ordering](DSH-GUI-ON-PI.md#catalog-refresh-ordering--october-15)
at **ea3775bff3d520cfd4d6cba70ef946120beaeb32** prevents older background reads
from undoing confirmed restore/rename state or clearing selection. Source and
fresh ordinary each pass **401/two optional skips/zero failures**, 83 files/all
46 Harness Chromium files, two workers per cohort/unchanged bounds. Twelve common
cases and an original 513×715 GUI/actual Host case prove the defect and correction;
controls preserve seeded history and add no inference. All 1,013 compiled files
match ordinary; Node/dependencies, supplier GUI/CSS, three sealed inventories,
selection/four review processes and Qwen catalog verify. Eleven packaging/boundary
checks pass with the public engine gate closed. New-head hosted, installed/live/
physical/Office and complete migration/platform gates remain open.
[Portable checkpoint](../release/harness-workspace-ordering.json).

[Restore-row qualification](DSH-GUI-ON-PI.md#restore-row-observation--october-15)
at fixture **42573b6** passes source/ordinary **388/two optional skips/zero failures
each**, 81 files/all 45 Harness Chromium files, two workers per cohort/unchanged
bounds. Held actual restore replies reproduce premature opening; the original
Archive-button barrier qualifies Undo/Unarchive without product changes. All
1,013 compiled files, three sealed inventories, selection/four review processes
and Qwen catalog verify preserved. A separate stale controller catalog-refresh
race was reproduced; the catalog-ordering fix above supersedes it. Hosted/live/installed/Office/full migration
gates remain open. [Portable evidence](../release/harness-restore-row-qualification.json).

[Structured question batches and original plan review](PI-QUESTIONS.md#structured-batches-and-original-plan-review--october-15)
now bind the original DSH question and full-plan controls to the existing Pi owner.
Complete validated answers, exact tool-row hide/reopen, Request changes without
approval, saved-plan reopening and disabled detail image fetching qualify through
the actual SDK and original Chromium UI. Eight additional public MIT plan inputs
are pinned; layout/CSS stay original and the supplier selection is 591 files.
With fixture **14224cb**, source and ordinary each pass **388/two optional
skips/zero failures**, across 81 files/all 45 Harness Chromium files. A controlled
wrong-tab toolbar action proves a missing fixture precondition; explicit verified
work-tab selection preserves production permissions and every image/action check.
The earlier 387/one image failure/two skips remains historical, with its sole
cause unproven. [Fixture evidence](../release/harness-browser-toolbar-qualification.json).
All 1,013 compiled application files remain d8520d5; the preceding 2,149-input/
dependency parity and shared Qt/eleven packaging-boundary checks remain distinct.
[Portable checkpoint](../release/harness-question-batches-qualification.json). Owner installed/review builds, live providers,
remaining plan-mode/late-answer/draft and full migration/release gates stay open.

[Pi Home backend](HOME.md#pi-backend--october-15) removes the Home conversation
engine's DSH dependency through an explicit public SDK **1.1.0** opt-in. Both
selected-device and Assist modes pass actual isolated image-CMD/API proofs;
**54/54** Home/client and **9/9** shared SDK regressions pass. Native household
history, roles, durable action receipts, unknown-outcome fencing and explicit
model selection remain owned by the existing service. SDK-family/notice guards
and Home-only prompt projection qualify in the exact image. This is source plus
an unselected Linux image: DSH stays the legacy default, histories do not convert,
and NAS/live/physical/crash/installed/full migration gates remain open. All prior
1,007 compiled application files and owner review/selected artifacts are preserved.
[Portable evidence](../release/harness-home-pi-qualification.json).

[Sealed Linux candidate](DSH-GUI-ON-PI.md#sealed-linux-candidate--october-15) **20261015-064752-4cf0f74f** is qualified and unselected: **361 pass/two existing optional skips**, 78 files/all 44 Harness Chromium files, two workers and unchanged deadlines. All **24,307 inventory entries** verify; the 1,007 application files remain **6fd0b52**, with fixture follow-up **cd46c36**. It preserves 151 production npm instances and excludes browser test dependencies. The retained first clean failure is a proven late native closed observation; the corrected fixture waits for actual retained closure. Owner reviews, selection and services verify. Preceding hosted tests pass before Office public packaging refusal; engine, physical MX/activation, live/privacy/platform and full migration gates remain open. [Portable record](../release/harness-linux-candidate-qualification.json).

[Concurrent Jobs editor refresh](PI-JOBS.md#job-editor-survives-a-concurrent-refresh--october-15) at **6fd0b52fe5199fe599a7e3796d09800797024b6c** retains the user’s latest open/closed editor and unsaved task when a fresh history read commits. Controlled shared/original-GUI failures reproduce the defect; source/fresh ordinary **304/304 each** pass across 67 files/all 44 Harness Chromium files, six new common cases, unchanged two workers/deadlines/no skips. All 1,007 compiled/2,122 product/test inputs match; 20,702 dependency entries/151 npm instances, supplier GUI/CSS, original Office provider and source-built entry stay unchanged. Eleven packaging/source-boundary cases pass with the public gate closed. Owner reviews/selection/services verify. Preceding SDK Linux/macOS/Windows and Windows desktop pass; wider MCP receipt, native packaging/Windows job, new-head/installed/live/full migration gates remain open. [Portable evidence](../release/harness-jobs-editor-refresh.json).

[Public-source Office entry](HARNESS-OFFICE-PREVIEWS.md#public-source-office-entry--october-15) at **622300056a989dfc0d3456db223fa79d2675267b** replaces the opaque npm entry with all 32 public preferred TypeScript files under MPL-2.0, explicit 0.1.3-augmentor.1 identity and complete build/source/notices. Source/fresh ordinary each pass **298/298 across 66 files/all 44 Harness Chromium files**, plus six formats and separate native viewers on both. All 1,007 compiled/2,121 executable inputs match; original GUI/CSS/provider upstream hashes and unchanged 49 engine files verify. Fresh dependencies are 20,702 entries/151 npm instances; the removed opaque entry/FFI closure is explicit. Eleven packaging/source-boundary checks pass with the public engine gate closed. The separate **8 GiB** engine link still OOMs. Owner reviews/selection/services remain untouched; hosted/native/MX physical/licence/distribution and full migration gates remain open. [Portable evidence](../release/office-rebuild/source-entry-qualification.json).

[Peer Models refresh qualification](HARNESS-MODELS.md#peer-refresh-qualification-ordering--october-15) reproduces the stale first-window Context field after real peer maintenance and uses one explicit original Refresh before editing. Driver **cba66bce67e2f16fb5b03050c38b74972c10f10d** passes source/ordinary **298/298 each** across 66 files/all 44 Chromium files with unchanged bounds; eight common scope cases retain fencing. Fixture follow-up **1d20c5c4789863423eb893add1745d025ed30e1c** passes the complete shared/native Office file **24/24 each** using exact admitted archive bytes. All 925 application bytes stay at c78c832; dependencies, original GUI/provider and owner reviews/selection/services verify. Hosted Windows still has a retained Office failure; new-head hosted, Office source/licence/distribution, live/installed/platform and full migration gates remain open. [Evidence](../release/harness-model-peer-refresh.json).

[Native caller-output ownership](HARNESS-OFFICE-PREVIEWS.md#native-caller-output-ownership--october-15) reserves a descriptor-bound PDF and preserves changed regular/symlink targets through failure. At **c78c832c7fadc3367e93520aabf87f768ea4fb4b**, source/fresh ordinary **297/297 each** across 66 files/all 44 Harness Chromium files and both original native viewers pass with unchanged bounds. The final sandbox probe excludes output/parent descriptors from parsing; separate scratch/output cleanup preserves the existing root-refusal contract. Exact source/package bytes, original GUI/provider/dependencies and owner reviews/selection/services verify. Default Wasm remains; native is opt-in. Shared provider cases enter three-platform CI; hosted, source/licence/distribution, durable/all-owner and full migration gates remain open. [Portable evidence](../release/office-rebuild/caller-output-ownership.json).

[Quiet SDK argument sampling](DSH-GUI-ON-PI.md#quiet-partial-argument-sampling--october-15) now flushes the latest partial after a quiet burst with its original request identity, and retires queued display on completion, Stop/replacement or exhaustion. At **4cfb98df91caf66402a266abfa802cc47ec505bd**, source/fresh ordinary **295/295 each** across 66 files/all 44 Harness Chromium files and both native viewers pass with unchanged bounds. Exact source/package bytes, dependencies, original GUI/CSS and owner reviews/selection/services verify. The preceding hosted test suites pass before Office public packaging refusal; new-head hosted, installed/live/platform and full migration gates remain open. [Portable evidence](../release/harness-trajectory-quiet-partials.json).

[Search Save commit observation](HARNESS-PLUGIN-PARITY.md#search-order-save-observation--october-15) replaces the fixture's immediate post-click order read with real held-mutation/stored-array/clean-card barriers. Controlled old code recreates the exact TypeError; the corrected full Search case passes. At driver **810153a88f1ee46121b547b69cdcd01f1c6b5f08**, source/ordinary **285/285 each**, 65 files/all 44 Harness Chromium files/15 shared DOM cases and unchanged bounds pass. All 925 application bytes stay at b3003bd; executable/dependency and owner review/selection/service parity verify. GUI/runtime/supplier source is unchanged. New-head hosted, live/installed/platform and full migration/release gates remain open. [Portable evidence](../release/harness-search-save-observation.json).

[Admitted native actor completion](HARNESS-OFFICE-PREVIEWS.md#admitted-native-actor-completion--october-15) registers sandbox identities before parsing and joins kernel exit/reaping before cleanup/capacity release. At **b3003bde58199288510698c21238a0d689f88c0f**, source/ordinary **285/285 each**, 65 files/all 44 Harness Chromium files/15 shared DOM cases/22 native-common cases and both original native viewers pass with unchanged bounds. Root identity is rechecked before metadata reads; incomplete ownership is quarantined. Compiled/executable/dependency parity and owner reviews/selection/services verify. The old failure's sole cause, hosted Free Search GUI failure, durable/all-owner/Office/source/distribution/migration gates remain open; no promotion follows. [Portable evidence](../release/office-rebuild/admitted-actor-completion.json).

[Original Office scratch ownership](HARNESS-OFFICE-PREVIEWS.md#original-provider-scratch-ownership--october-15) acquires Linux cleanup authority before the MIT provider copies documents. At **fc342300c57582de674bfcf3cc5a4b0c8477c493**, focused **19/19** and both original native viewers pass; source **281/282 with one retained killed-guard completion failure**, ordinary **282/282**, 65 files/all 44 Harness Chromium files/15 shared DOM cases and unchanged bounds. The source failure is not superseded by twelve isolated passes; full qualification/promotion remain false. All 925 compiled/2,051 executable files and unchanged dependencies match; owner reviews/selection/services are preserved. Actor-completion, durable/all-owner/crash, Office source/licence and full migration gates remain. [Portable evidence](../release/office-rebuild/provider-scratch-ownership.json).

[Late native canvas placement](RELEASE-0.2.12.md#current-source-late-canvas-placement--october-15) now recovers a displaced static effect through a bounded deferred correction. At **2458816ed4dc43a2e0d442d0e1ee8ce4e437d520**, source/ordinary **272/272 each**, ten common Activity cases and ten-phase real X11/KWin CPU/Mesa-OpenGL proofs pass. Python/Qt is **878 pass/45 identified skips** per tree, with test-only fixture follow-up **7dfcb1bd83218927d5faac3edcb94f90091ba744** tracked separately. Compiled/dependency bytes, original GUI and owner reviews/selection/services are preserved. New-head hosted, physical/installed, Office source/licence/lifecycle and wider migration gates remain open. [Portable evidence](../release/harness-canvas-reconciliation.json).

[Bounded live-owner Office drain](HARNESS-OFFICE-PREVIEWS.md#native-guard-loss-and-bounded-live-owner-drain--october-15) makes the cleanup supervisor Node's direct child, with a separate broker/kernel death kill and private admission/result pipes. Stopped/killed guard fixtures fail before and drain/remove native scratch after; earlier owner/group/replacement-root cases remain. At **edf50db97437fc4212e7f9c33bc800bd08d423aa**, source/fresh ordinary **272/272 each across 64 files**, all 44 Harness Chromium files/15 shared DOM cases, two workers/unchanged deadlines/no skips and both original native-backend viewers pass. All 921 compiled/2,048 executable files match; dependencies/Node, supplier GUI/CSS and owner reviews/selection/services remain preserved. Eleven packaging/boundary cases pass with the Office gate closed. 2929 SDK/Windows desktop pass; its broader test stages pass before a real flare geometry failure, cause unproven. All-owner/pre-admission/caller-PDF/outer-provider/durable/physical/font/security/distribution/OS and migration gates remain. No default, installed or binary promotion follows.

[Independent native Office cleanup](HARNESS-OFFICE-PREVIEWS.md#independent-native-scratch-cleanup--october-15) uses exact Linux process handles and a private separate-session guard before document/font copying. Real owner/broker-group loss and stopped-tree owner-loss failures now drain observed actors and remove native scratch; a replaced root is preserved. At **8ce4334dde84af07625dbc51c5f21b1be35e4240**, source/fresh ordinary **270/270 each across 64 files**, all 44 Harness Chromium files/15 shared DOM cases, two workers/unchanged deadlines/no skips and both original native-backend viewers pass. All 921 compiled/2,048 executable files match; dependencies/Node, supplier GUI/CSS, reviews/selection/services and canonical changes remain preserved. Eleven packaging/boundary cases pass with the Office gate closed. 271 SDK passes Linux/macOS/Windows, including 15 shared prompt DOM cases each; its broader tests pass before Office packaging refusal. Guard loss/stall, pre-ready/caller-PDF/outer-provider/power-loss/durable recovery, font/security/distribution/OS and full migration gates remain. No default/native promotion, installed update or binary follows.

[Shared prompt catalog ordering](AUGMENTOR-HARNESS.md#prompt-editor-catalog-ordering--october-14) retires older replies/errors after newer reads, mutations or close, and prevents overlapping automatic polls. A real held pre-create catalog reproduces the missing saved choice and original delete-confirmation timeout; five DOM regressions fail before and pass after. At **5eeaf86710524b4f444dac96a7a905484000b438**, source/fresh ordinary **267/267 each across 64 files**, all 44 Harness Chromium files and 15 common DOM cases, two workers/unchanged deadlines/no skips pass. Full Browser **121/121** and actual offscreen Qt prompt-editor proof pass. All 921 compiled/2,048 executable files match; supplier GUI/CSS, production dependencies/Node and owner reviews/selection/services remain unchanged. Eleven packaging/boundary cases pass with the Office gate closed. Common DOM checks are added to Linux/macOS/Windows CI; their new-head hosted, installed/physical and broader migration acceptance remain open. No installed update or binary follows.

[Trajectory companion qualification](DSH-GUI-ON-PI.md#trajectory-companion-readiness--october-14) confirms the actual private memory service before the two strict original-GUI tests. A 1,500 ms startup barrier reproduces the on-demand warning failure; explicit readiness passes without changing product memory bounds, warnings, GUI or compiled bytes. At **0b72246f9215b5a84d7d46e4951fa42c556da86c**, source/fresh ordinary **252/252 each across 62 files**, all 44 Harness Chromium files, two workers/unchanged deadlines/no skips pass. All 921 compiled files retain preceding bytes; 2,047 executable files match and dependencies/Node stay unchanged. Eleven packaging/boundary cases pass with the Office gate closed. Reviews/selection/services and 38 canonical changes are preserved. b6 hosted passes both Trajectory tests but retains one prompt-editor confirmation failure; the older second-proposal cause, new-head hosted and wider installed/platform/migration gates remain open. No installed update or binary follows.

[Native Office forced cleanup](HARNESS-OFFICE-PREVIEWS.md#native-forced-cleanup-and-parent-ownership--october-14) fixes a proven broker-scratch leak after hard termination. The parent now owns the exact scratch identity; the broker guards its creator and handles creator death. At **97a2fac94c2366532085eb74b495418e7920b6de**, source/fresh ordinary **252/252 each across 62 files** pass, all 44 Harness Chromium files, unchanged workers/deadlines/no skips, plus explicit native viewer runs on both. All 921 compiled / 2,047 executable files match; 20,847 dependency entries/155 npm instances/Node 24.19.0 remain unchanged. Eight focused cases include frozen owned-tree termination and actual owner crash with a responsive broker. Eleven packaging/boundary cases pass with the gate closed. Current/prior review inventories/processes, selection/drafts and services are preserved. Simultaneous/unresponsive loss, pre-launch/post-publication/power-loss recovery, other native/font/security/distribution/OS and migration gates remain. Preceding c6 SDK/Windows desktop pass; broader CI retains two actual Trajectory/nested failures, causes unproven. No installed update or binary follows.

[Opt-in native Office integration](HARNESS-OFFICE-PREVIEWS.md#opt-in-native-provider-integration--october-14) at **15b1d8d22c25bcfae015c8ba836b7ad2e07052b5** preserves the original MIT provider/queue/GUI and adds an authored isolated Linux x64 converter. The pinned kit remains default; `AUGMENTOR_OFFICE_BACKEND=linux-native` is for separate development qualification. Source/fresh ordinary **250/250 each across 62 files** pass, all 44 Harness Chromium files, unchanged two workers/deadlines/no skips, plus separate original native-backend viewer runs on both. All 921 compiled and 2,045 executable files match; dependencies remain 20,847 entries/155 npm instances/Node 24.19.0. Eleven packaging/boundary cases pass with the existing gate closed. Actual six-format/font/bounds/isolation/normal cancellation tests qualify; forced termination, large font/layout, macro/password, source-notice/installed and other-OS gaps remain. Current/prior review inventories/processes, selection/drafts and services are preserved. No installed update or public binary follows.

[Native Linux Office feasibility](HARNESS-OFFICE-PREVIEWS.md#native-linux-office-feasibility--october-14) at **af60044882dd576d7a5a202791092d324b3bd383** passes a standalone authored six-format conversion, negative isolation, font-catalog, actual 192 DPI raster and startup/export-dispatch process-cancellation probe. The separate controlled full Wasm link still OOMs at its 6 GiB cap despite verified one-thread flags; neither prototype changes the pinned Host backend, original GUI or public packaging gate. **11/11** packaging/source-boundary cases pass. Read-only postflight verifies both current/prior review inventories (24,305/24,288 entries), review processes, selection and 38 canonical changes; services/drafts are preserved. Native provider/font/limits/cache/queue/GUI/installed/source-notice integration and OS adapters remain required. [Reproducible recipe and exact evidence](../release/office-rebuild/README.md#native-sandbox-feasibility-probe) are published; no binary or installed update follows.

[Cross-window Models invalidation](HARNESS-MODELS.md#cross-window-models-invalidation--october-14) adds operator-only non-secret revision hints to the existing poll transport. Stale forms keep unsaved text but lose editing/discovery authority until an explicit fresh read; settled own-write stamps and epoch checks prevent old replies from restoring it. Original GUI/CSS/supplier records and current owner reviews/selection are preserved. At **8ed59df73540f85134ea9bd08348e60be063b99c**, source/fresh ordinary **244/244 each across 61 files** pass, all 44 Harness Chromium files, two workers/unchanged deadlines/no skips. All 911 compiled files, 2,034 executable source/test/fixture files and 20,847 dependency entries/155 npm instances/Node 24.19.0 match. [SDK 38607443364](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38607443364) passes Linux/macOS/Windows including 31 account/model cases each. Running 24,305- and 24,288-entry review inventories/processes, earlier reviews, selection/drafts and services remain unchanged. [Validate 38607443464](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38607443464) passes GUI/core/native/inventory checks (main Node 1,200 pass/23 existing skips/zero failures, secondary 116/116; Python 875 pass/45 existing skips), then refuses the retained Office packaging source/rebuild gate. This source change is not in the owner review; installed/live/physical/release gates remain open.

[Original Pi account sign-in](HARNESS-MODEL-ACCOUNTS.md) adds the original MIT DSH dialog with supported SDK prompts, callback/manual-code races, metadata-only durable receipts, cancellation and no replay. At **039308ef0c7dee6e9089789f3652ef7590e31d10**, strict check/build, focused 41/41 and source/fresh ordinary **236/236 each across 60 files** pass, including all 44 Harness Chromium files. Authored-provider evidence uses real FileAuthStorage/Host/Chromium, callback/manual-code races and cold interruption. All 911 compiled files match; 20,847 dependency entries/155 production npm instances/Node 24.19.0 stay unchanged. Real provider, installed and new-head hosted acceptance remain open. The MIT selection is 583 files, with exactly three account presentation inputs and no DSH backend/analytics. Owner review/selection/services and the independent Office build remain preserved.

[New separate MX account review](HARNESS-MX-REVIEW.md#current-separate-review--account-controls-october-14) is source ce22aada5865fb72cb2ecedf895a0cc6496bcaf8, tested application 039308e, artifact 284285891fa618ff29cff2922f5689f0d1b892fa288f9ef451e6c4637c8b42ff / 24,305 entries. Source/ordinary/sealed-candidate cohorts each pass 236/236 across 60 files. Exact executable/profile and real original GUI confirmation QA show nine registered OAuth choices, zero stored accounts and no SDK login/model/tool work; full inventory verifies after startup/browser checks. Prior review processes/artifact/drafts/selection remain preserved. ce22 SDK contracts pass Linux/macOS; Windows refuses eight tests' inherited-ACL temporary root before SDK admission. The test-only private-child correction at **9a27612c60618741811a2dd49ba07456904f1f14** passes [SDK workflow 38603587310](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38603587310) on **Linux, macOS and Windows**, including all 24 common account cases, ordinary-parent refusal/native receipt verification and subsequent platform/workspace checks. Privacy checks and production bytes are unchanged; broader hosted/package gates remain separate.

[Stored Pi account qualification](HARNESS-MODELS.md#stored-pi-account-sign-out--october-14) at **6c0d85c5c89993f1741618c1630a3f9ca5da72ed** adds the original MIT DSH sign-out confirmation and non-secret OAuth route metadata. Supported SDK logout retains provider/profile/environment keys; busy/stale/type/queue/goal refusals, uncertain commits, held settlement and operator revocation qualify. Source/fresh ordinary **217/217 each across 57 files**, all 43 Harness Chromium files, 908 matching compiled files and unchanged 20,847 dependency entries/155 npm instances/Node 24.19.0 pass. The supplier selection is 582 files with exactly two account presentation inputs. Initial build/stale-output and relative-path preparation failures stay retained. Owner review/selection/services and Office build are preserved. This is the historical sign-out checkpoint; the current sign-in scope is linked above. Live/provider, installed/migration, new-head hosted and public-release gates remain open.

[GUI qualification readiness](DSH-GUI-ON-PI.md#gui-qualification-readiness--october-14)
at **be7bcb4634df94ac1587d80b9dcf70a9c93fd65c** fixes test drivers' inherited-fieldset
readiness and final request-metadata barriers. Controlled main/hover/frame cases
fail before the native-disabled predicate correction; the first legend stays usable.
The old nested immediate assertion fails against a held client event poll despite
three canonical received requests; after release the original view/cold reopen show
all three with unchanged calls/results/Stop/no-replay checks. Focused **22+1** and
source/fresh ordinary **182/182 each across 52 files** pass, all 43 Harness Chromium
files, unchanged workers/deadlines/no skips. Runtime/GUI/908 compiled files and
complete dependency/Node bytes remain unchanged. a0c0101 CI passes prior GUI/core/
native checks then refuses Office packaging; exact older hosted ordering and new-
head/full migration acceptance remain open. Owner review/install/services survive.

[Linux Office engine source preparation](HARNESS-OFFICE-PREVIEWS.md#isolated-linux-engine-build--october-14)
verifies the exact official Core/Emsdk, shipped patches/shim and Emscripten 4.0.10.
Actual Core diff matches the shipped source patch. Debian 12/GCC 12 configuration
fails and is retained; Debian 13/GCC 14 with a fresh build passes configuration and
reaches final WebAssembly linking, where `wasm-ld` is killed and the container
exits 1 with OOMKilled=true under its 6 GiB limit. Failed state is retained.
Reproducible definitions, inventories and pins are public; private process identity stays local. Nine existing gate tests
pass without relaxing refusal. No engine binary, exact entry source, rendering or
public distribution qualification is claimed; installed/review/services are unchanged.
Latest 81094b3 Validate 38571935767 has 1,162 pass/two original GUI failures/23
existing skips and no cancellation; causes and new-head acceptance remain open.

[Pi draft meaning preservation](AUGMENTOR-HARNESS.md#live-prompt-improvement-and-ambiguity--october-14) at **c543b75e1cbed744b4c94030e3d61a0dc2d5d43c**
adds a strict keep-original model response and explicit precedence over ambiguous
editing advice. Source/ordinary **5/5 each across four files** pass with 908 matching
compiled files and unchanged dependencies/Node. Actual local-Qwen original Harness,
Qt and loaded Browser pass three transactions/Undo plus one delivered-output cancel,
five requests including a seed, exact parent history/native bytes and private input
boundaries. Semantic results remain mixed and one 60-second timeout is retained;
this is not a semantic or latency guarantee. The attempted disposable Qwen mapping
has no effect with inherited reasoning:false. No owner profile/service/review build
changes. The owning guide records failures, cleanup, platform and release limits.

[New Session input ownership](DSH-GUI-ON-PI.md#new-session-input-ownership--october-14)
at **7987447efc56146e47f919322d514916b0cb69ef**
freezes outgoing input before asynchronous creation, preserves its old draft,
confirms the requested owner and rejects stale selection/error updates. Controlled
old-tree Chromium reproduces new intent saved to the old draft and empty new
Send, matching the retained narrow Insights failure class; exact hosted ordering
is unobserved. Source/ordinary **179/179 each across 51 files**, all 42 Harness
Chromium files, 908 matching compiled files and unchanged 155 production npm
instances/Node qualify. Five pure cases now join the existing three-platform CI
matrix; new-head hosted/installed gates stay open. Owner builds, drafts and
production model/speech state are preserved.

[Actual Blender CLI workflow](HARNESS-PLUGIN-PARITY.md#live-blender-cli-workflow-and-retained-inspection--october-14)
at public **1d6c30f**/runtime **737bdf9** uses local Qwen, an isolated external MCP
process and Blender 5.2.1 on a disposable scene. One create/save, summary and reopen
verify an eight-vertex/six-face cube, material and unknown-to-prompt receipt; an
independent Blender reopen agrees. Four requests/three originals plus one held-code
Stop retain aborted generation/unknown effect/no replay and an unchanged scene.
Cold original TOOL/Result/reload preserves five requests/four originals/native bytes
without new execution. No external GPL-marked source is copied/bundled; owner
processes/artifacts/model/speech settings and broader acceptance gates remain.

[Runtime listener ownership](AUGMENTOR-HARNESS.md#runtime-listener-ownership--october-14)
at **737bdf92f3a4c8166c3600e5a0c3cf25c4bab6f8**
preserves a winning socket after a failed bind and holds the listener until
public SDK shutdown finishes. Real-main bind/drain fixtures reproduce both old
violations, then pass with the existing launch/journal test and unchanged deadlines.
The 60b7c54 CI owner-test cancellation remains recorded; its precise interleaving
is unproven. Source/ordinary **146/146 each across 23 files** pass, 908 compiled
files match, and 155 production npm instances/Node stay unchanged. No owner
artifact or model/speech configuration changes. New-head hosted and release gates
remain open.

[Actual Playwright workflow](HARNESS-PLUGIN-PARITY.md#live-playwright-workflow-and-retained-inspection--october-14)
at public **60b7c54**/runtime **7b9a703** proves a fresh external 0.0.79 MCP process,
local Qwen, one navigation/click/random receipt/close and two owned snapshot reads.
Six requests/three successful MCP originals, then one held-navigation Stop with
aborted generation/unknown effect/no replay qualify. Cold original Trajectory and
reload preserve seven requests/four originals/native bytes without reconnecting
MCP or inference. Fixture failures remain retained. Owner review/installation,
production settings and broader plugin/live/platform/release gates stay preserved.

[Instruction source links](AUGMENTOR-HARNESS.md#instruction-source-links--october-14)
at **7b9a7037c3433f8ad25760c3bdd2a0f4182cd253**
reference captured Pi run options and distinguish literal current SDK/provider
system presence, loaded-file hashes and ambiguous equal text. The bounded optional
annotation preserves capture policy and primary snapshots; complete source
attribution remains unavailable. The existing DSH layout, automatic-resource
loading policy, installed selection and fresh owner review remain unchanged.
Source/ordinary **138/138 each across 20 files** pass; 908 compiled files match,
155 production npm instances and bundled Node stay unchanged. Retained initial
missing-link/QtTest-environment failures, broader live/platform and Office release
gates remain explicit.

[Fresh private MX review](HARNESS-MX-REVIEW.md) now runs public
**9f5bc70a2aac9a974aa656cfadd53cca08737048**, including the **7987447** New Session
fix, listener ownership and instruction links. Product 0.2.13/Pi 1.1.0, managed
release **20261014-145102-22cbe428**, artifact
**f55e256e80c1c5345b17a65b24e3d01694fdbc99799e4325dd558173e3357e35**,
**24,288 entries** verifies after candidate-selected **179/179 across 51 files**
and actual runtime/browser startup. All 42 Harness Chromium files are included;
908 compiled files match, dependencies/components/846 notices retain the immediate
base. Fresh read-only local-Qwen/keyless/local-inspection profile has no imported
history/credentials or initial inference. Private browser opening is queued;
owner acceptance is pending. Installed 97897cf/draft and both prior feedback
profiles remain preserved. The owning guide records mixed provenance, retained
preparation failures and hosted/platform/public-release gates.

[GUI recovery preparation](DSH-GUI-ON-PI.md#cold-reopen-and-input-admission-test-barriers--october-14)
at **7910acdac34d4c72c7e35a7752ae740a99165246** reproduces departing cold-Host
RPC refusals and early input Stop's unknown receipt. The tests retire a held-refresh
document before shutdown and distinguish inspected/acknowledged preparation from
actual delivered-provider Stop. No product/UI/dependency changes occur. Source/
ordinary **126/126 each across 43 files** pass at two workers, unchanged deadlines/
no skips; compiled 905-file set/bytes, 155 npm instances and Node stay unchanged.
Preceding 37da933/Validate38547232811 passes these two older cases but fails narrow
Insights Send readiness and Jobs pointer hit-testing; causes/new-head acceptance
remain unproven. Keep these failures, broader live/installed/physical/platform and
release gates open. Current owner preview/draft/candidate/feedback are preserved;
a fresh review build still needs qualification before any installed adoption.

[Explicit memory-only llama.cpp mode](CONTROLLED-MEMORY.md#memory-only-llamacpp-request-mode--october-14)
at **5318959c1b4346bcaa293983206e767a45d4e1f2** preserves saved/default choices
and refuses running-engine changes. Source/ordinary Python **35/35 each**, Node
**18/18 each** and pinned-engine four-call failure/flag/archive checks pass.
Idle-start real Qwen/Hindsight completes six stages in **18.90 seconds**; the fresh
actual Pi/shared-companion sequence passes in **53.90 seconds**, both six-stage
batches, correct preference/new parent facts, exact old branch/cold brief/tool
receipt, one tool execution, no new branch recall, inherited capture exclusion and
unchanged parent bytes. Earlier default/load-confounded failures stay retained.
The option is not adopted in production; models/services/preview/draft/candidate/
feedback remain preserved. Fixtures are stopped/no-restart/data retained. Broader
load/semantics/installed/physical/platform/distribution acceptance remains open.

[Memory claim selection and engine deadlines](CONTROLLED-MEMORY.md#extracted-claims-and-engine-deadlines--october-14)
at **aac3bad18f38ca61fa4129b414849758ecdb22fa** prefers eligible extracted claims
per scope over generated pages, with page fallback and unchanged limits/labels.
Heading-only blocks are excluded; the installer aligns Reflect with the existing
45-second ceiling. Strict check/build and source/ordinary **177/177 each**, 24 files,
905 matching compiled files/155 unchanged npm instances, plus Python **30/30** pass.
Real 6027df0 Pi/Hindsight/Qwen proves exact native brief/tool/branch/cold boundaries;
its old preference was wrong and page update stopped. The new 45-second seed
completes six stages. Current-source first-parent preference/read/native snapshots
pass, but its next update stops at relationship consolidation after one 45-second
timeout, attempt zero, budget retained. No retry/reset or full current live-sequence
pass is claimed. Fixtures are stopped/no-restart/data retained; production Qwen/
memory healthy, installed preview/draft/candidate/feedback preserved. Broader
semantic/live/installed/physical/platform/distribution acceptance remains open.

[Native managed-memory originals](CONTROLLED-MEMORY.md#native-managed-memory-request-snapshots--october-14)
at **6027df00dc0456b2b63b5263b402ba0f5761997d** persist applied bounded briefs
in native request ancestry after final payload hooks. Historical branches/cold
reopen restore selected originals without current recall; empty/invalid/unavailable
records do not fall back. Edit cuts exclude later request snapshots. System text
recognition excludes assistant/user/metadata quotations; unsupported encodings stay
unavailable. Native-write refusal stops dispatch, independent of optional capture.
Strict check/build and source/fresh ordinary **173/173 each**, 24 files, two workers,
unchanged deadlines/no skips pass; exact 905-file compiled tree/155 npm instances
and Node contract match. SDK/provider/native fixtures qualify tool context, one
execution, unchanged parents, cold replay, capture-off, override and failure paths.
Earlier real Hindsight/Qwen proofs retain their refs; new live/installed/physical/
full-context/platform acceptance remains. Native unredacted 6,000-character-per-
request retention is documented separately from diagnostic/bank deletion policy.
Preview/draft/candidate/feedback preserved; no service/model/dependency/UI change.

Published **8ff9ed5 / Validate 38526385602** passes locked-DSH build/SDK and all
subsequent native/interaction/recovery/first-run checks, dependency inventory and
extension notices. Debian packaging then refuses the existing Office exact-source/
engine-rebuild gate. Its SDK platform matrix and Windows desktop workflow pass.
The x64 Windows command/delegation qualification has job-settlement timeouts,
root cause unproven; macOS 14/26 packaging retains unreviewed Sharp/libvips licence
and missing Koffi licence-text failures. Keep these scopes/new-head CI separate.

[Jobs evidence retention](PI-JOBS.md#inspected-evidence-survives-fresh-refreshes--october-14)
at **d88b1d441d58839b099d47bead423867d4e9bd02** preserves opened native/provider
evidence and excerpts through legitimate fresh summary refreshes. Snapshot reads
finish before summary replacement; one bounded displayed section/status seat
survives only the same owner/generation/access/job/child. Changed scope, unavailable
jobs, current errors and reset clear it. Actual original DSH pointer and inspection
tests preserve open evidence, retained callbacks, exact parent history and no
inference. Separate controlled scope receipts qualify clearing/no automatic reads.
Strict check/build and source/fresh ordinary **42/42 each** across nine files pass,
two workers, unchanged deadlines/no skips; 902 compiled files match/155 production
npm instances and bundled Node unchanged. Preceding 4c58e2b/38521486184 failures
remain retained; exact hosted interleaving/full new-head CI remain unproven.
App/draft/candidate/feedback preserved, Qwen/speech/memory healthy. Broader owner,
plugin/live/privacy/migration/platform and Office public-release gates remain.

[Original hover-only action preparation](DSH-GUI-ON-PI.md#hover-only-workspace-actions--october-14)
at **36024aae780635daaa38f9920b5f6750611c08cc** uses row scroll/stability, actual
hover and stable control hit-testing before one click. The original Rows CSS
fixture reproduces zero width after row movement and reacquires hover after two
moves. Complete workspace/session/Context/native-compaction/navigation source
and ordinary **10/10 each** pass, two workers, unchanged deadlines/no skips.
Application/supplier/layout/dependency and installed/candidate/feedback/draft
identities stay preserved. Latest preceding 4c58e2b/Validate 38521486184 retains
workspace zero-target and Jobs native-evidence erasure assertions. Exact old
motion/new-head CI are unproven; the linked Jobs follow-up reproduces and fixes
fresh-refresh evidence retention without weakening assertions or stopping polling.

[Accepted Search choice](HARNESS-PLUGIN-PARITY.md#accepted-search-source-choice--october-14):
owner chooses the tested MIT alternatives. Historical 0.1.0 repository identity
is no longer required for that source choice; identity/360 behavior remain
unconfirmed, with representative/installed/platform acceptance still required.

[Jobs controls, cold receipts and current Qwen](PI-JOBS.md#displayed-controls-cold-receipts-and-current-qwen--october-14)
at **8a441bb76e83eef509f6f0cd26e958736d5b6d7b** keep displayed Start/Stop/evidence
usable during inspection, fence older replies and preserve each control's disabled
state. Actual held-response GUI cases and a controlled owner-switch probe qualify
no lost actions/old data or cross-owner busy clearing. Operator exact duplicate
lookup now precedes cold parent loading, with changed fingerprints refused.
Strict check/build and source/ordinary **32/32 each**, no skips/deadline changes,
902 matching compiled files/155 unchanged npm instances pass. A real isolated
current-Qwen reply uses one distinct SDK child, one request/zero tools, the same
parent owner/model, no copied parent transcript and single accounting/notification.
Cold duplicate/native reads create no agent and preserve both files exactly.
Before-fix failures/provenance corrections are retained; broader live/physical/
installed/platform/distribution work remains. App/draft/candidate/feedback unchanged.
Validate **38516251396** at 092e5a1 fails one composition workspace-menu pointer
observation (zero-sized target), cause unproven. Investigate with actual UI evidence;
keep that hosted failure and Office/Windows/macOS release gates separate.

[Actual public Office wrapper rebuild](HARNESS-OFFICE-PREVIEWS.md#actual-public-wrapper-rebuild--october-14)
at **1598961772d31848291559d8755f491af702b09e** builds public b19bb73 with its
frozen lock/original command and recorded Node/pnpm/TypeScript/tsdown. Of all
36 pinned entry code/declaration files, 28 match; three bundles/four declarations
differ and native-process output is absent. RTL/printer-discovery differences
show a code gap beyond a version label. The available 190-commit history lacks
the corresponding module/RTL addition. Latest npm 0.2.0 archive integrity verifies
but ships no entry TypeScript source; native frame-forwarding source/prebuilds
and Koffi are not a wrapper-source or full-engine qualification. Nine existing
Office gate tests pass. Pins, runtime/GUI, app/draft/candidate/feedback are unchanged.
Keep the public gate: exact entry preferred source, actual engine rebuild and
linked/native/notice/distribution acceptance remain required. The Core tag and
recipe prerequisites verify; no engine compilation or new artifact is claimed.

[Displayed Goal actions during pending inspection](PI-GOALS.md#displayed-actions-during-pending-inspection--october-14)
at **552ba40f16cb0823b60796f014eca4ff37e0ad0d** qualify a shared original-DSH/
inspection frontend fix: a pending read no longer silently discards an enabled
Pause click. A held older active response cannot undo the one admitted pause;
exact references, stale drafts, owner scope and no retry remain. A deterministic
two-read Search fixture also releases all held inspections once, preserving
disabled-before-confirmation and the complete original card workflow. Source/
ordinary **12/12 each**, strict check/build and 902 matching compiled files pass,
155 npm instances unchanged. Failed preparation/before-fix probes are retained;
older intermittent CI causes are unproven. App/draft/candidate/feedback are unchanged.

[Validate 38510383733](HARNESS-PLUGIN-PARITY.md#ci-readiness-barriers-and-retained-failures--october-14)
at d1fce92 passes locked-DSH build/SDK, existing Goal/Search cases and all later
native/recovery/interaction/first-run checks. Debian packaging then refuses the
unqualified Office preferred-source/rebuild requirement. Keep that gate; do not
infer public redistribution from private-preview identity. New-head hosted,
live/migration/installed and macOS/Windows distribution acceptance remain required.
Jobs has a similar read-ticket/action pattern worth investigating with actual
held-response evidence; it is not changed or qualified by the Goal correction.

[Actual Pi memory boundaries and unfinished-page fix](CONTROLLED-MEMORY.md#actual-pi-memory-boundaries-and-unfinished-pages--october-14)
at **1b69cc79d045c0a7bcc6861fbae2ae38d45d8ec6** excludes whitespace-terminated
engine markers from new/old cached pages without rewriting cache or retrying.
Common Python 37/37 and Node context/client/provenance 12/12 pass, no skips.
An isolated real shared companion/controlled Hindsight/current-Qwen Pi sequence
passes recall/capture, same-parent newer facts, historical branch exclusion,
inherited-capture exclusion and exact cold native history in 92.57 seconds.
The new six-stage job completes at attempt zero; the older page timeout remains
stopped and is not relabelled successful. Exact earlier memory-system snapshot
replay is unqualified; branches skip current recall. Synthetic evidence is
retained with the fixture stopped/no-restart; production services are healthy.
Installed preview/draft, sealed candidate and feedback profile stay unchanged.
Broader live/migration/voice/platform/distribution gates remain open.

[Latest hosted CI result](HARNESS-PLUGIN-PARITY.md#ci-readiness-barriers-and-retained-failures--october-14):
Validate 38507846631 at 1a903df completes with Debian Goal paused-state and Search
pending-save GUI failures; causes remain unresolved. Source/Home/all Handy jobs
pass, package jobs are skipped. Local success does not close these failures;
Windows lease/teardown and macOS notice/package gates also remain required.

[Isolated current-Qwen memory-engine qualification](CONTROLLED-MEMORY.md#isolated-current-qwen-engine-qualification--october-14)
at **ada6e4378093bf50613e07b6f35702fbab6a24c0** passes actual controlled Hindsight
0.10.0 failure/no-retry/archive preservation and live six-stage relationship/
project memory in 75.42 seconds, within unchanged budgets. A labelled disposable
container/volume and explicit independent PostgreSQL/API/gateway ports preserve
production services and owner data. The exact source extension hash verifies;
the fixture is stopped/no-restart, synthetic data retained and production memory/
Qwen healthy. This is engine-layer evidence; Pi capture/recall/branches, physical
voice, migration and broader platform/live/privacy/distribution remain required.
Current app, draft, candidate and manual feedback profile remain unchanged.

[Search test interception lifetime](HARNESS-PLUGIN-PARITY.md#ci-readiness-barriers-and-retained-failures--october-14)
keeps the selective DevTools channel open through the original GUI workflow,
preventing queued continuations from racing channel disable. Source/ordinary
actual GUI cases pass without product/dependency/UI or assertion/deadline changes.
Hosted 38504933586 reaches all archive/workspace/Search workflow assertions at
16db511, then fails only that driver-error check. Its older GUI timeout remains
unproven; new-head full Debian acceptance is still separate. Working preview,
draft, immutable candidate and feedback profile remain unchanged.

[CI readiness barriers and retained failures](HARNESS-PLUGIN-PARITY.md#ci-readiness-barriers-and-retained-failures--october-14)
wait for both admitted archive provider receipts before counting requests and
for a confirmed private Search snapshot before the original card's single click.
A held actual UI read verifies disabled/writable controls; observation failures
retain synthetic DOM evidence without bearer URLs. Source/ordinary 57/57 and
local Node 1,150 passes/six existing skips qualify at two workers with unchanged
assertions/deadlines. Earlier Debian TinyFish and archive/cascading failures remain
explicit; exact old GUI cause and new-head hosted acceptance are unproven.
Product, candidate, working draft and feedback profile stay unchanged. Separate
Windows lease/teardown and Mac notice gates remain; no unknown action is replayed.

[Original GUI build and separate MX feedback profile](HARNESS-SPREADSHEET-PREVIEWS.md#hosted-contracts-and-isolated-mx-feedback--october-14):
source **abfb9395044286e6fa4e504aa3dd8904247cb49a** passes the complete Application
SDK platform matrix on Linux/macOS/Windows after the portable overlay and test
file-URL corrections. The qualified 454db9d Linux search candidate is also running
in a separate private read-only/local-Qwen feedback profile with keyless search,
no imported owner data/credentials and no provider credentials inherited from
its launcher. Its live operator RPC, exact profile paths, PID, modes and initially
empty history verify. The private URL is retained only in ignored local state;
its Codex browser opening is queued. The installed 97897cf preview remains idle
with an unsent draft; busy is a maintenance veto, not proof of active inference.
No selection/restart/draft removal occurs. Broader installed/live/privacy/public
redistribution and platform rollout gates remain open.

[Portable original-GUI dependency resolution](HARNESS-SPREADSHEET-PREVIEWS.md#portable-gui-dependency-resolution--october-14)
fixes the Windows temporary-overlay path comparison so FortuneSheet resolves its
original nested Immer 9.0.21, rather than incompatible project 11.1.4. The same
path boundary preserves the selected Context adapter. Three build regressions,
strict check/build, nineteen source and sixteen ordinary spreadsheet/context
cases pass. Source/supplier/layout/dependency pins and existing candidate/installed
identities stay preserved. Random generated overlay comments explain changed
chunk hashes; fresh GUI build byte reproducibility is not claimed. New-head
hosted platform build/contract acceptance is pending; broader platform rollout
still follows MX owner acceptance.

[Qualified unselected search MX candidate](HARNESS-PLUGIN-PARITY.md#qualified-unselected-search-mx-candidate--october-14),
source **454db9d9915724b53998e187c30c2943a0d7d3b2**, product **0.2.13**,
release **20261014-032413-b4cd8c8b**, artifact
**964d1cdef122aab51fd46510f897a35d1bd391e97d4f7ae1f52983160569f3e5**, passes source/ordinary/
complete candidate **491/491 across 98 MX files**, two workers, matching Node/QtTest,
unchanged deadlines/no skips. All 24,279 entries/902 compiled files/52 search
records verify; 155 npm instances, nine unchanged dependency/Node native bytes,
846 notices retaining the preceding 833 and original bodies qualify. Separate
managed Qwen source/ordinary/candidate owners each switch mode on the same
AgentSession and perform two official Debian search-turn reads with exact cold
history and no saved synthetic key in model events. The initial candidate fetch
failure remains WEB_PROVIDER_ERROR with transport cause unresolved; later success
does not close outage/quota acceptance. Current 97897cf remains selected/running
with Native busy/draft flags, so no shutdown/activation occurs. Guarded installed
owner acceptance and the wider migration/live/privacy/distribution/platform gates
remain open; no merge/public binary/DSH retirement occurs.

[Keyless and API modes in the original Plugins page](HARNESS-PLUGIN-PARITY.md#keyless-and-api-modes-in-the-original-plugins-page--october-14)
at **454db9d9915724b53998e187c30c2943a0d7d3b2** bind both search workflows to existing Linux Native owners using original DSH
controls. Separate settings/keys/drafts, same-AgentSession mode reload and pending
collision recovery qualify. Strict check/build, source/ordinary **491/491 across
98 MX files**, matching Node/QtTest, two workers, unchanged deadlines/no skips,
all 52 selection records/902 compiled files and 155 unchanged npm instances/eight
unchanged native files pass. Source/ordinary real Qwen managed Hosts each search
and fetch official Debian data with two search-turn tools and exact cold history;
earlier failed live outcomes remain scoped and unexplained. Qwen/Breeze/Resonant
Voice are online without restart/tuning. Current 97897cf preview and its busy
owner draft stay preserved; guarded installed, historical identity/360, broader
plugin/live/privacy/distribution and platform acceptance remain open.

Historical library-only checkpoint (Host/settings scope superseded above):

[MIT keyless engine/public fetch library](HARNESS-PLUGIN-PARITY.md#mit-keyless-engine-and-public-fetch-library--october-14)
at **68ab32100ac0fef63374d8cb17618d174d72095e** selects public DDDMUC 6c39792 engines, shinjiyu 0ceaa19 helpers and original DSH
MIT d743267 HTTP provider/address/body policy. It preserves keyless search/fetch
through one supported Pi SDK owner with frozen config, bounded and cancellable
fallback, safe source filtering, per-hop public DNS/address pinning and original
charset/status/truncation. Twenty source/notice records verify; only ipaddr.js
2.5.0 adds one pure-JS MIT supplier, for 155 instances, with eight previous native
bytes identical. Strict check/build, six focused cases and source/separate ordinary
**488/488 across 98 MX files** pass, two workers, matching Node/QtTest, unchanged
deadlines/no skips; all 902 compiled files match. Source/ordinary current-Qwen
owners each search official Debian sources and fetch its documentation with two
calls (source observes Bing-empty → DuckDuckGo; ordinary uses Bing) and exact cold history, without owner data/keys/model/GPU changes.
This is an unmounted library: Host/private mode/config/GUI and role/collision/
reload/inspection qualification, historical 0.1.0 identity/360 behavior, sealed/
installed and broader migration/platform gates remain. The matching-name public
0.1.0 candidate has conflicting MIT metadata/Apache file notices and is not
copied; identity is unproven and an optional owner question remains pending.
Current API settings/card, selected 97897cf and the qualified Wiki candidate
remain unchanged; no default backend migration or preview activation occurs.

[Original Free Search card/private Pi settings](HARNESS-PLUGIN-PARITY.md#free-search-settings-and-original-card--october-14)
at **1612f20b85ae9b98f2331c59cdc017f2aa41b270** mounts the complete MIT supplier card in Plugins with multiline keys, original
pointer drag/fetch/clear/discard and DSH theme controls. Mode-0600 exact-revision
operator settings bind opt-in tools only to Linux Native non-delegated owners;
public AgentSession reload retains those owners and checks both reserved names.
Unknown/stale writes fence their supplier sequence and retain staged drafts;
inspectors/Browser gain no configuration/tool grant. Strict check/build, ten focused cases and source/separate ordinary **482/482 across 97 MX files**, two workers, Node 24.19.0, matching QtTest/PySide6/shiboken6 6.8.2.1, unchanged deadlines and no skips.
All 32 server/client selection records and compiled ordinary bytes verify;
production retains 154 npm instances/eight unchanged pre-Node native files.
Qwen/Breeze/Resonant Voice are healthy, CPU recognizer loads without recording,
and source/ordinary isolated real Qwen search calls each confirm the unconfigured result with
exact cold history. Source/ordinary qualification does not establish paid-engine,
keyless, sealed/installed or other-platform acceptance. Source selection is public;
owner keys/profile are not copied. The selected 97897cf and qualified Wiki candidate
stay unchanged; fresh Native status remains busy with a draft, so no shutdown or
activation occurs. All wider accepted migration/distribution gates remain open.

[Free Search public source and SDK library](HARNESS-PLUGIN-PARITY.md#free-search-public-source-and-sdk-binding--october-14),
implementation **baf8b7708a50df0f88e1e4f94d61556fbd98e300**, retains public MIT
MochiNek0 1.6.0 / 2fab277 provider and original 1,598-line card source. All 29
installed supplier files match the public npm archive; active composition remains
unproved and no private source/config/key is copied. One existing Pi owner's
extension executes original API-provider search/fetch, with frozen config,
credential redaction, partial-result retention, Stop and HTTP/body budgets.
Four cases and a nine-case search/pointer/HTML focus pass. A moving-frame fixture
reproduces the old coordinate strategy losing a click; two-space preparation
fixes that strategy without product/CSS/deadline changes. The prior broad HTML
failure remains explicit. Three pure-JS MIT dependencies bring production to 154
instances; eight existing pre-Node native bytes stay identical. Final source/separate
ordinary **476/476 across 95 MX files** pass at two workers with matching Node/
QtTest, unchanged deadlines/no skips. All 29 server/two client source records and
compiled supplier/notice bytes verify. This is an opt-in library:
Host/private settings/original GUI wiring, scope/collision checks, keyless-reference
behavior and representative live/installed acceptance remain required. No default
backend or owner credentials are migrated. The optional owner question is pending;
preserve both historical keyless and configured API paths. Selected 97897cf and
qualified Wiki artifact 12b403f remain unchanged, with a Native draft. All other
accepted migration/platform/distribution gates remain open.

[Qualified unselected Wiki MX candidate](HARNESS-PLUGIN-PARITY.md#qualified-unselected-wiki-mx-candidate--october-13),
source **12b403f3c707c829d6936797e2a73ed35078ec94**, product **0.2.13**,
release **20261013-232107-a7bb6ab7**, artifact
**ca1736dd3a109fb5c7a08c356fbfc16bdfff753d7edecabe292dc6ec1c0da6c3**,
combines the preceding Metafolder/privacy/branch work with original Wiki tools,
skills, Plugins settings and explicit action review. Source/ordinary and the
full candidate-backed cohort each pass **471/471 across 94 MX files**, two workers,
matching Node/QtTest, unchanged deadlines/no skips. Five packaging/seven licence/
three assembly cases per source/ordinary tree pass. All **24,045** entries verify;
734 compiled files, dependency/native bytes and supplier/brand selections match.
Its 833 notice/provenance files retain all preceding 788, add Office/Wiki records
and preserve original bodies. New private notice assembly refuses changed native
bytes/tampered baselines/staged or linked destinations. The first incomplete
candidate and standalone-driver import failure remain labelled unqualified.
One isolated current-Qwen `wiki_query` through the candidate succeeds, preserving
its page and exact cold history. Current 97897cf Native/Host, owner draft and
Qwen/Breeze remain unchanged; Native is busy with a draft, so no activation occurs.
Fresh idle/guarded installed acceptance and wider plugin/live/crash/distribution/
platform/full migration gates remain open. Hosted new-head CI is separate.

[Original Wiki action review](HARNESS-PLUGIN-PARITY.md#wiki-action-inspection-and-explicit-review--october-13),
implementation **92195a815a8b9871321ec6197c8dc70780a1ac0d**, uses original
DSH disclosure/JSON/risk controls in Plugins and links exact loaded native actions
to Trajectory. Explicit hash-bound review preserves unknown originals and permits
new intent; the original native call never replays. Attested dead Linux leases
are retained before explicit release; live/unattested owners remain fenced.
Strict check/build, eight focused cases and source/separate ordinary **471/471 across
94 MX files** pass, with absolute prepared QtTest Python, matching Node/QtTest,
two workers, unchanged deadlines and no skips. Production retains 151 npm instances,
eight previous pre-Node native files and all 39 Wiki records plus two SOURCE files.
Selected/running 97897cf and unselected dfcdfb9 are unchanged; the installed Native
window remains online with its draft. Sealed/installed vault acceptance,
mid-supplier-mutation crash repair, external editors, optional git and wider
migration/distribution/platform gates remain open. New-head hosted CI is separate.

[Current live-service check](HARNESS-PLUGIN-PARITY.md#current-live-service-readiness-and-isolated-qwen-test--october-13)
supersedes the earlier stopped-service/pending-preference checkpoint. The owner
authorizes restoration if offline; Qwen/Breeze/Resonant Voice are already online,
so no restart occurs. Qwen/Breeze stay on RTX 5090 with unchanged context/
concurrency/precision and CPU ASR/VAD. The cached CPU recognizer loads, and one
isolated current-Qwen Pi read completes with exact cold history and no owner data
copied. Its initial missing-adapter grammar error is corrected using the same
named llama.cpp adapter already enabled in the preview; product/server settings
are unchanged. Physical voice and wider live-provider/plugin acceptance stay open.

[Original Plugins Wiki settings](HARNESS-PLUGIN-PARITY.md#wiki-settings-in-the-original-plugins-page--october-13),
implementation **24bd37297acd417d9e64013e61d440e6b1cc7c52**, stages enable/vault/
query/routing in the copied DSH form and applies the profile through existing Pi
owners. Public resources discovery supplies/removes bundled skills; original
Vault routing now receives configured folders. Strict check/build, 13 focused
cases and source/separate ordinary MX cohorts pass **467/467 across 92 files**,
two workers, matching Node/QtTest and no skips. Actual GUI/SDK checks preserve
native history/Host PID/raw vault data, reject stale peers and active turns,
retain failed application as pending, recover explicitly and cold-open the form.
Inspectors receive no configuration/path grant. Fresh production retains 151 npm
instances/eight pre-Node native files and all 39 Wiki records plus two SOURCE files.
Current installed 97897cf and unselected dfcdfb9 remain unchanged; neither contains
this Wiki work. Owner draft/model/speech state is preserved. Sealed/installed and
live acceptance, receipt reconciliation, optional git and full migration/public
distribution/platform gates remain open. New-head hosted CI is separate.

[Wiki core source binding](HARNESS-PLUGIN-PARITY.md#wiki-core-source-binding--october-13)
at **53ea139**, with exact supplier CRLF bytes preserved by **64ae1fc**, mounts
the six original MIT Wiki Tools operations and nine original MIT skill bodies
through the existing supported Pi owner. Strict check/build and source/separate
ordinary MX cohorts each pass **464/464 across 90 files**, two workers, matching
Node/QtTest and no skips. Actual SDK checks verify all six operations, read-only
and Browser boundaries, the approved query skill and uncertain-action owner Stop.
Fresh production staging retains 151 npm instances and eight pre-Node native
files; all 39 copied/adapted records verify. Wiki requires an explicit private
vault profile; GUI configuration, reconciliation and installed acceptance remain
open. It is not present in the older dfcdfb9 immutable candidate. Selected/running
97897cf and the owner's draft, models and speech remain preserved.

Hosted run **38444711258** at published **a9ba86a** passes the GUI/SDK stage and
fails the later Debian build on the explicit Office public source/rebuild gate.
This supersedes the preceding head's GUI failure statement for that run only;
new-head hosted validation and full migration/public distribution remain open.

[Original GUI readiness qualification](DSH-GUI-ON-PI.md#original-gui-qualification-motion-and-navigation--october-13),
driver **d77a436**, passes **458/458 across 88 MX files**, two workers, unchanged
deadlines and no skips. The actual rail-motion case reproduces a click reaching a
neighbour; stable geometry/active finite animation preparation now dispatches once
to the intended control, retaining infinite decoration and original Undo holds.
Metafolder inspection waits for document replacement/completion; workspace Rename
uses observed input focus/value. The matching QtTest focused run passes 65/65.
No application, supplier, dependency or installed artifact changes. Preceding
a9e8966 CI has one Rename failure before packaging; earlier remote causes and
new-head hosted qualification remain separate. Owner draft, selected 97897cf and
unselected dfcdfb9 remain preserved. Full migration and release gates stay open.
Additional driver d77a436 checks against that candidate's actual bundled Node/
runtime/SDK/GUI pass 11/11 across six files; all 23,940 entries verify afterward.
The driver stays outside the immutable artifact. These additional cases do not
alter the older sealed count or qualify installed-owner/hosted acceptance.

[Office production source/notice validation](HARNESS-OFFICE-PREVIEWS.md#linux-packaging-source-review--october-13),
implementation **647dd1a**, passes **28 focused packaging/security cases** and fresh
151-instance production staging. It pins 49 engine/41 entry files and exports the
39 engine source/recipe files with original notices; all eight dependency-native
files retain preceding ordinary bytes. The public source snapshot identifies
entry 0.1.3 while npm is 0.1.5, and two shipped engine source files differ. Exact
entry preferred-source and engine rebuild qualification remain open. Debian now
verifies the bundle and explicitly refuses public redistribution; no Wasm-wide
exception or binary release occurs. Installed 97897cf, its Native draft and the
unselected dfcdfb9 navigation candidate remain unchanged. Full migration gates
remain open; this packaging scope is distinct from previous GUI qualification.
Preceding f2e2d3e CI fails three original-browser cases before packaging (brand
expansion, Metafolder target retirement and streamed arguments). All three pass
locally together at two workers, without deadline changes; their remote cause is
unresolved. Inspect run 38437616022 and the shared pointer/fixture lifecycle before
claiming reliability or changing test expectations. New-head CI remains separate.

[Metafolder navigation follow-up](HARNESS-METAFOLDERS.md#navigation-follow-up--october-13)
repairs the actual staged collapsed-rail Search gap without changing original UI
geometry/CSS. Strict check/build and 12 focused cases pass; folder/Home/Up/hidden,
keyboard/rail/focus/view choices create one workspace conversation, preserving
parent history and request counts. The 86-file cohort adds the navigation case.
Runtime **dfcdfb9 / 20261013-190500-3bf1e21f** is qualified and unselected: source/
ordinary **454/454 across 86 files**, five packaging/seven licence cases each,
**204 sealed checks across 28 files**, all **23,940** entries verified. Artifact
**59d2bb7bebd6869379e87a00200fb7e234b306e6af2a5ee8d38b4ee76dfb1b2b**.
Only the Meta client/provenance changes; original CSS/dependencies/notices remain.
Current Native draft and old selected/immutable checkpoints are preserved. Fresh
idle/guarded installed acceptance and full migration gates stay open. Prior Linux
CI now reaches Debian packaging, where Office Wasm notice policy remains a gap.

[Preceding qualified unselected Metafolder candidate](HARNESS-METAFOLDERS.md#qualified-ordinary-and-immutable-candidate)
is runtime **207aed2 / 20261013-183219-4621b4e3**, product **0.2.13**, artifact
**7907ad98577ca21c1444957fb5c21aa8ecef553a0e64d6021d83629ae7939276**.
Final source/ordinary each pass **453/453 across 85 files** plus five packaging
and seven licence cases; **203 sealed checks across 27 files** and all **23,940**
entries pass. It combines the copied Metafolder UI, inspector cue, managed privacy
and Linux branch recovery. Supplier/dependency/native/brand bytes are preserved;
the two updated GUI notice/provenance records and two added MIT records are explicit.
Current **97897cf** remains online with a Native busy/draft flag; no shutdown or
activation occurs. A fresh comparator and guarded installed acceptance remain
required. Earlier unselected candidates are retained checkpoints. Full migration,
owner/plugin/live/privacy/distribution/platform and remote CI gates stay open.

[Original Metafolder source binding](HARNESS-METAFOLDERS.md) adds an explicit Plugins
toggle, the copied MIT UI and private revisioned grouping while retaining current
pin/archive/Fork/shortcut owners. Nine focused feature cases pass, including actual
pointer grouping, colour/rename/order/delete, cold origins and zero added inference.
Tested implementation is **207aed2**; subsequent records are documentation-only.
The full 85-file MX cohort passes **453/453** with two workers and no skips; the seven old licence fixture failures now
pass with a proper synthetic root manifest and unchanged production inventory rules.
No selected artifact, owner draft, model or speech service is changed. The packaged
qualification above supersedes the source-only scope; installed acceptance,
remaining plugin flows and all wider migration gates stay open.

[Original scoped inspector source follow-up](DSH-GUI-ON-PI.md#original-scoped-inspector--october-13-source-follow-up)
restores the persistent read-only cue in an existing DSH header slot. The loaded
Browser/bridge test now exercises the original Trajectory/Context controls rather
than prototype IDs, retaining scoped rejection, native-history equality and zero
extra inference. Implementation **d42b3f9** passes strict check/build and **10/10
focused cases across four files**; new-head remote CI remains separate. No installed
release is patched; current Native draft and combined unselected candidate remain.

[Custom-plugin parity and live-service audit](HARNESS-PLUGIN-PARITY.md) identifies
all twelve reference integrations and the missing named Pi workflows. Metafolder
1.2.1 public MIT source is pinned at a5332d9. At that inspection its old full-seat
shadow needed adapters preserving current pin/archive/keyboard/draft owners.
The subsequent source binding above now supplies those faces; installed and full
plugin acceptance remain open. No private source or owner grouping data is copied.
At the earlier October 13 audit the configured local Qwen endpoint was unreachable;
the GPU manager served no model and speech services were stopped. The
[current live check](HARNESS-PLUGIN-PARITY.md#current-live-service-readiness-and-isolated-qwen-test--october-13)
above supersedes that stopped/pending-preference status. Native `modelReady` means picker
configuration, not provider health. No live inference/speech success is claimed.
At that historical inspection the owner stop/restore preference was pending;
no service/settings/draft was changed.
Current installed appearance runtime and latest combined unselected candidate
below remain preserved. Full migration/platform/live/privacy gates remain open.

[Qualified unselected combined Linux branch publication](HARNESS-BRANCH-PUBLICATION.md#qualified-ordinary-and-immutable-candidate)
finishes attested Fork/Edit saves after denied writes or SIGKILL at each link.
The same native child and later user work survive explicit recovery with no
inference or child agent creation during publication. Public persisted SDK label/
compaction/discovery equivalence, changed/foreign/private records and cleanup
refusal pass. Strict check/build, **443/443 across 82 MX files** and five packaging
cases pass. Separate ordinary matches those counts; **192 sealed checks** and all
**23,922** entries verify in candidate **20261013-160540-d88ebd3c**, runtime
**2c4ca0b**, artifact **e04c46a57b8fd6a013551418c4271337a181136ccb49ca2ab5d07e17219432ce**.
It includes the privacy guard below, preserving GUI inputs, suppliers/dependencies
and licence bytes. Unattested legacy partial children and further-platform adapters
remain open. Current Native has a draft/busy flag; no shutdown/activation occurs.
Require a fresh idle comparator and guarded adoption/installed acceptance. This
is the latest qualified candidate; the older privacy artifact remains a checkpoint.

[Qualified unselected managed Pi privacy](PI-PRIVACY.md#qualified-ordinary-and-immutable-candidate) enforces
the process opt-out at all three SDK creation paths. Real preceding chat,
improvement and specialist wire cases fail when inherited telemetry overrides
SettingsManager; corrected fixtures preserve explicit headers without attribution.
Strict check/build, **432/432 across 81 MX files** and five packaging cases pass.
Separate ordinary also passes 432/432 plus five packaging cases; **181 sealed
checks** and all **23,918** entries pass in candidate **20261013-145220-9a44aaaa**,
runtime **4f017bf**, artifact **747ed46b92cf5ebf95ba42c3aa4b2039d3d87c72ea1be05b14f4c6cff4c5d826**.
GUI input/supplier/licence/dependency bytes remain. Current installed MX remains the
appearance runtime below; Native is busy with a draft and remains online/ready.
Its launcher already opts out. No shutdown/activation occurs. Require a fresh idle
comparator and guarded adoption; live/privacy/public distribution/platform/CI and
full migration gates remain open.

[Current installed Harness appearance](HARNESS-APPEARANCE.md#ordinary-and-installed-mx-qualification):
runtime **97897cf**, private MX **20261013-142001-1f7f7f96**, product **0.2.13**,
artifact **05c20ef7bfb07c926cacc8d548a0dc734e77c4c68c9a57aab9efa551327f7ada**,
selected and running. Original Light/Dark/System choices persist across origins;
System and live peer hints work without creating agent work or a conversation.
Source/ordinary each pass **415/415 across 79 files** plus five packaging cases;
**163 sealed checks** pass. All **23,914** entries verify, with twelve histories,
drafts/profiles/router state preserved and all 247 saved files identical at adoption. Supplier
sources/CSS/licences/dependencies remain unchanged. A fresh private HTTP link is
provided for manual owner opening; browser policy prevents reading the old error
tab. Stable address/authentication/reconnect/placement, partial publication repair,
full migration/live/privacy/public distribution/platform/CI gates remain open.
Further OS implementation awaits owner MX feedback. Earlier selections below
are dated checkpoints superseded by this installed qualification.


[Preceding installed MX ancestry recovery](HARNESS-BRANCH-CONTROLS.md#ordinary-and-installed-pre-input-ancestry-qualification--october-13): runtime **d79e476**,
release **20261013-124421-a8c9d4c5**, product **0.2.13**, selected and running.
Artifact **ca3a937eb4ec8cd286b62032accf1cbffdf8efe2b064eb03b699989438493266**.
First-input Edit persists earlier custom/goal ancestry before returning creation,
without a synthetic message, extra inference or child AgentSession at publication.
Source/ordinary each pass **402/402 across 77 files** plus five packaging cases;
**149 sealed checks** pass. All **23,909** entries, twelve histories/queues, drafts,
profiles and model processes verify. The installed e0c60f1 logo/theme GUI remains
byte-exact, with identical dependencies, licence bodies and 580 MIT/108 Apache
records. Browser automation is blocked on the old error tab; manual opening uses
the current private HTTP link. Partial publication repair, browser origin/theme
persistence and full migration/custom-plugin/live/privacy/distribution/platform/CI
gates stay open. Further OS implementation awaits MX feedback.



The dated records below are historical checkpoints. Their source-only and
selected/running statements apply to those checkpoints; the linked current
qualification supersedes them.

[Qualified streamed arguments source](TRAJECTORY-TOOL-ARGUMENTS.md): final strict
check/build and 70 MX files pass **357/357**, plus five packaging cases. Capture IDs
and exact predecessor revisions reject lost updates without inventing arguments.
Observed two-window shortcut races now use attested settings revisions and defer
notifications during a pending edit; genuine peer/authority changes and unknown
writes remain fenced, with no replay. Supplier GUI/CSS/records and dependencies
remain unchanged. Ordinary/installed acceptance follows; selected MX stays timing
008ef295 / 20261013-030020-abfa89ec. Earlier source counts below are checkpoints.

[Streamed Trajectory arguments](TRAJECTORY-TOOL-ARGUMENTS.md) connects public Pi
argument snapshots to the original pending Tool/Payload seats. Strict check/build
and 70 source MX files pass **354/354**; the held-provider original GUI test proves
zero dispatch before release/Stop and one real read after completion, with no replay
on browser reopening. Bounded Unicode patches preserve request/call scope and show
missing/invalid/overflow gaps. Supplier layout/CSS/580 MIT/108 Apache records remain
unchanged. Ordinary/installed acceptance follows separately; selected MX remains
timing 008ef295 / 20261013-030020-abfa89ec. Full migration and platform gates stay open.

[Installed original Context timing](CONTEXT-TIMING.md#ordinary-and-installed-mx-qualification--october-13): runtime **008ef29551406fa08f21508d548603a6f9200f81**, private MX **20261013-030020-abfa89ec**, product **0.2.13**, artifact **5d6596b90da90856cfa1b670bf5be6f6c58c52e0ea3b08786bbc22ae6a19253e**, selected and running. Source and ordinary each pass **349/349 across 68 files** plus five packaging cases; thirteen immutable tests and actual original Context/Insights acceptance pass. All **23,885** entries and twelve histories/queues, drafts, profile/auth/model and production/router state are preserved. Apache-2.0 dashboard layout/CSS/card/strip and all 580 MIT GUI records remain intact; one already-marked timing seat changes. Older logs stay explicit. Full migration/live/privacy/public distribution/platform and known CI gaps remain open; prior selection statements below are historical checkpoints.

[Original measured Context timing](CONTEXT-TIMING.md): the copied Apache-2.0
Timing Stats card and strip now receive bounded public Pi SDK step/model/tool/UI
intervals, with explicit partial/older-log coverage and no inferred throughput.
Original layout/CSS remain intact; only one already-marked supplier seat changes.
Strict source check/build and 68 MX files pass **349/349**, plus five notice/workspace
cases. Ordinary artifact and installed acceptance are separate gates; selected MX
remains model-lifecycle runtime 79ee4ff / 20261013-013249-f43fa0d0. Full migration,
live/privacy/public distribution and further-platform gates remain open.

[CI publication checkpoint](HARNESS-MODELS.md#ci-publication-checkpoint-and-platform-gaps): inspected head 336d3af is not fully green. Windows build fails on the spreadsheet overlay/Immer default export; Mac packaging refuses unreviewed Darwin Office/libvips licences. Other reported contracts/component/desktop/source/Home checks pass; Debian/ARM completion remains unverified. No platform implementation or blanket licence approval is added. The verified selected/running MX lifecycle below is unchanged.

[Installed MX model lifecycle](HARNESS-MODELS.md#ordinary-and-installed-lifecycle-qualification--october-13): runtime **79ee4ff4c3b7e205833f20f936843ce37886b1cd**, release **20261013-013249-f43fa0d0**, product **0.2.13**, artifact **ac0a3fad21de2808a9cb37a7ec7748668234991335aea08b436fb37810144663**, selected and running. Source and ordinary each pass **342/342 across 66 files** plus five notice/workspace cases. Six immutable candidate lifecycle cases and final byte/inventory/owner GUI proofs pass; all **23,880** entries, twelve histories/queues, draft/attachment/profile/auth bytes and production/router state are preserved. Original GUI/CSS/580 MIT/108 Apache records remain unchanged. Full migration/model-management/live/privacy/public distribution/platform gates stay open; prior installed selections below are historical checkpoints.

[Model configuration lifecycle source](HARNESS-MODELS.md#model-configuration-lifecycle--october-13) now reconciles complete-file configure, checked guided setup, manual reload and original explicit refresh through existing Pi sessions. Final strict check/build and 66 MX files pass **342/342**, zero failures/skips/cancellations; the two-owner registered-provider regression reproduces on the prior ordinary 7f44288 and passes on corrected source. Five notice/workspace cases pass. Complete SDK fields/catalogs, registered-provider overrides and unrelated virtual routers stay supported without another execution owner. Abort/error/profile replacement blocks new work until explicit repair/confirmation. Supplier GUI/CSS/dependencies/notices and owner model/speech state are unchanged. Ordinary/installed qualification follows separately; current selected/running remains 340327d / 20261013-002217-5b1307b9. Full model-management/P0/P1/live/privacy/public distribution/platform gates remain open.

[Installed MX Models qualification](HARNESS-MODELS.md#ordinary-and-installed-mx-qualification--october-13): runtime **340327d6a554094d9ce9d54dcdd0810c08e5b245**, release **20261013-002217-5b1307b9**, product **0.2.13**, artifact **91c9df4354d38dca589be0a231b0c6dd2e4b9559af5c7c923eff0268eedced05**, selected and running. Source and ordinary each pass **334/334** across 65 files, plus five notice/workspace cases. Guarded immutable adoption, actual installed GUI acceptance and all **23,880** entries pass, preserving all twelve histories/queues and owner profile/model/router state. Full migration/live/OAuth/virtual/advanced/privacy/public distribution/platform gates remain open; earlier source-only selection statements below are historical checkpoints.

Qualified implementation **340327d6a554094d9ce9d54dcdd0810c08e5b245**: [Original endpoint discovery](HARNESS-MODELS.md#endpoint-discovery-source--october-13) now connects the copied candidate picker to bounded OpenAI/Anthropic listings, with local installed catalogs, public Pi credential resolution, scoped page coverage and cancellation. Strict source check/build and 65 MX files pass 334/334 plus five notice/workspace cases. Three new runtime MIT files retain two verbatim/one marked records; three existing GUI files are marked for coverage/default hints, with layout/CSS and other supplier records preserved. Ordinary/installed/live/OAuth/virtual/advanced/full P0/P1 gates remain open; selected MX stays 95e0fb2 / 20261012-222001-6b609cae. No installed restart or owner state change occurs.

Qualified source **efc0dd564dd2ae2b68c86f50ad83fa53a8eea4a0**: strict check/build, **323/323** across 64 MX files and five notice/workspace cases pass. [Original Models settings source](HARNESS-MODELS.md) adds the copied MIT provider/editor/custom/model-list forms to private Pi configuration, preserving hidden fields and native ancestry, with stale-edit and unconfirmed-application guards. MIT GUI selection is 580 files (17 new verbatim); Apache dsh-context stays 108. Endpoint discovery, OAuth/virtual/advanced controls and complete P0/P1 qualification remain open. Source checks are recorded separately from ordinary and installed acceptance; selected MX and its running Host remain shortcut runtime 95e0fb2 / 20261012-222001-6b609cae. The prior Native PID is absent; this source turn performs no Native restart.

[Installed original keyboard shortcuts](HARNESS-SHORTCUTS.md#ordinary-and-installed-mx-qualification--october-12): runtime 95e0fb240bb000653ff5b122ac737b59c05ee2b8, private MX 20261012-222001-6b609cae, product 0.2.13, artifact 3a469a23bcb0e07524b96952ee637e73e70d148bf9c565a6d500ef140ed73238, selected and running. Source and ordinary Node 24.19.0 each pass 315/315 across 62 files plus five notice/workspace cases. Copied registry/reference/recorder/General row, key hints, accepted private preferences and existing action owners qualify through actual two-client/SDK/HTTP tests and installed keyboard recording/reload/restore/search acceptance with no subsequent inference. All twelve owner histories/queues, draft/attachment bytes, profile values/revision and router arguments remain preserved; all 23,844 installed entries pass. MIT GUI is 563 files; Apache dsh-context remains 108. Original Insights is left open. Full migration/privacy/live/public distribution/platform/fixed-input/native/physical gates remain open; earlier selection statements below are historical checkpoints.

[Qualified original shortcut source](HARNESS-SHORTCUTS.md#qualified-source-checkpoint--october-12): unselected source check/build and the exact 62-file Node 24.19.0 MX cohort pass 315/315, zero failures/skips/cancellations, matching QtTest, two workers and unchanged deadlines; five notice/workspace cases pass. Copied registry/reference/recorder/General row and keyboard hints use private accepted original-protocol preferences and existing Pi actions. Actual two-client stale review/reset/navigation/file/rename/fork/new-session checks preserve fixture originals without subsequent inference. MIT GUI is 563 files; prior records and Apache dsh-context 108 stay unchanged. Ordinary/installed qualification follows separately; current selected/running stays HTML e4c8663 / 20261012-210709-6242b91f. Full migration/privacy/live/public distribution/platform/fixed-input/native/physical gates remain open.

[Installed original HTML previews](HARNESS-HTML-PREVIEWS.md#ordinary-and-installed-mx-qualification--october-12): runtime e4c8663b2a5e57a676837e0892505fbe8b237af7, private MX 20261012-210709-6242b91f, product 0.2.13, artifact c02dc8cfd35bf77b9d0741412a76c1bfdc4a06d6a9989bb9124237f14dd30335, selected and running. Source and ordinary Node 24.19.0 each pass 307/307 across 60 files plus five notice/workspace cases. Actual installed static/interactive HTML, original General switch, local assets, pointer action, resource/root reload, mode retirement/tab close and sandbox observations preserve fixture originals with zero subsequent inference. All twelve owner histories/queues, drafts/attachments, settings values/revision and router arguments remain preserved; all 23,813 installed entries pass after GUI use. MIT GUI is 541 files; Apache dsh-context remains 108. Original Insights is left open. Full migration/live/privacy/public distribution/platform gates remain open; earlier selection statements below are historical checkpoints.

[Qualified original HTML source](HARNESS-HTML-PREVIEWS.md#qualified-source-checkpoint--october-12): unselected source check/build and the exact 60-file Node 24.19.0 MX cohort pass 307/307, with zero failures/skips/cancellations, matching QtTest, two workers and unchanged deadlines; five notice/workspace cases pass separately. Copied static/interactive HTML, original General switch, private capability/CAS settings and scoped opaque frames use Pi authorized complete bytes. MIT GUI is 541 files; Apache dsh-context remains 108. Original supplier records/CSS, production dependencies/native and model/speech state remain preserved. Ordinary/installed qualification follows separately; current selected/running remains spreadsheet runtime 64d5291 / 20261012-190657-be20be18. Full migration/live/privacy/public distribution/platform gates stay open.

[Installed original spreadsheet previews](HARNESS-SPREADSHEET-PREVIEWS.md#ordinary-and-installed-mx-qualification--october-12): runtime 64d52917684307cb2a29c75e908209c83d4f06de, private MX 20261012-190657-be20be18, product 0.2.13, artifact 231dd41c550624399cea35a3c6e2d7244d938fb751c83d80373643f2b290e676, selected and running. Source and ordinary Node 24.19.0 each pass 301/301 across 58 files plus five notice/workspace cases. Actual installed original grid/warnings/sheets/readonly/scroll/reload/tab acceptance preserves native history with zero subsequent inference. Eleven prior histories, drafts/attachments, profile values/revision and model-router arguments are preserved; one additional empty Linux placeholder has no history or request. All 23,790 installed entries pass. MIT GUI is 527 files; Apache dsh-context remains 108. Full migration/live/privacy/public distribution/platform gates remain open; preceding selections below are historical checkpoints.

[Installed original Office previews](HARNESS-OFFICE-PREVIEWS.md#installed-mx-qualification--october-12): runtime d0642d58f3edfbf9211e61ef60ffbe636141e301, private MX 20261012-084425-89e511a9, product 0.2.13, artifact 731357a72f03ac54deb57973b9d51b3c140f9f5ada6c29f0c0220d153165e983, selected and running. Source and ordinary Node 24.19.0 each pass 300/300 across 57 files, plus five notice/workspace cases. Original Office/PDF/font/zoom/Retry widgets and bounded MIT provider/queue use Pi authorized bytes; actual installed DOCX pages/font/zoom/reload pass in an isolated profile without subsequent inference. Owner Context/Insights reads preserve eleven histories/queues, drafts/attachments and profile values/revision; all 23,764 installed entries pass. MIT GUI is 507 files plus seven runtime helpers; MPL kit/Wasm and Apache dsh-context retain separate notices. Broader format, three MIT declaration notice-sufficiency, source/rebuild/public distribution and full migration/platform gates remain open; preceding selections below are historical checkpoints.

[Installed original PDF previews](HARNESS-PDF-PREVIEWS.md#installed-mx-qualification--october-12): runtime 096e34fd3c0e69b420273b454931c3156af1f9c6, private MX 20261012-073915-27a8dcfc, product 0.2.13, artifact f6ca00d4b977689b48f1bfd97724ab12c7c67ad9385641726d9a4a5e2ab84e38, selected and running. Source and ordinary Node 24.19.0 each pass 295/295 across 55 files; two ordinary packaging cases pass. Original PDF page/text/zoom/tab widgets use the existing authorized byte reader and a reviewed local worker; real Chromium text selection and JPX/Wasm pass. Separate installed-profile original @file/chip/page/zoom/reload acceptance passes without subsequent inference; owner Context/Insights reads preserve eleven histories/queues, drafts/attachments, profile values and revision. All 22,776 installed entries pass. MIT DSH is 496 files; Apache-2.0 dsh-context remains 108 (92 verbatim/16 marked). PDF.js/font/decoder notices remain separate; the Liberation GPL/font-source/rebuild gate joins existing public distribution gates. Full viewer/migration/live/platform gates remain open; preceding selected/running statements below are historical checkpoints.

[Installed original literal prompt wrapping](CONTEXT-PROMPT-WRAPPING.md#installed-mx-qualification--october-12): runtime 15e8b9e596100298ce1cb59775cf79a8a889d2a0, private MX 20261012-061621-f54f9969, product 0.2.13, artifact 2728f73bad451ccfb4f23886a6fa1637ecf78940a95620dcc766bf2a7a02c169, selected and running. Source and ordinary Node 24.19.0 each pass 294/294 across 54 files; two ordinary packaging cases pass. The original two text controls and verbatim Apache-2.0 section registration use Pi's request-time hook with per-request revisions and preserved native/tool state. Eleven histories/queues and all 22,665 installed entries pass. Profile values and revision remain unchanged; Insights stays open. MIT DSH is 483 files; Apache-2.0 dsh-context is 108 (92 verbatim/16 marked). Complete migration/live/public packaging/platform gates remain open; earlier selected/running and unconnected-wrapping statements below are historical checkpoints.

[Installed original Fleet on Pi](CONTEXT-FLEET.md#installed-mx-qualification--october-12): corrected runtime a449d28b90e0d20877daae51a7075b765ce3ad12, private MX 20261012-052408-d60add65, product 0.2.13, artifact 3638106b09b6fcd4d15b39fedbd807e7a88e14c92a5eab20cf9ecf92920c4200, selected and running. Source and ordinary Node 24.19.0 each pass 283/283 across 52 files; two ordinary packaging cases pass. The copied graph/inspector/roster/comms widgets, ninth display preference and scoped read-only child links use exact-parent retained Pi records. All 22,657 installed inventory entries and eleven preserved histories/queues pass. Fleet Hide and the viewport are restored; Insights stays open. MIT DSH selection is 483 files; Apache-2.0 dsh-context is 107 (91 verbatim/16 marked). Coordinated Teams/mailbox, prompt wrapping and complete migration/live/public packaging/platform gates remain open. Preceding selected/running statements below describe their historical checkpoints.

[Qualified recorded family identities for the original Fleet view](CONTEXT-FLEET.md#qualified-source-and-ordinary-checkpoint--october-12): unselected source 1936fd7756b3beefb5dc2d72e923561e3ae6e48d, source and fresh ordinary Node 24.19.0 each pass 280/280 across 50 files; two ordinary packaging cases pass. The read-only exact-parent catalogue proves saved job/child identities and explicit pending/unavailable/unknown evidence without inference or usage attribution. All 133 dependency instances, Node/native bytes and 731 licence files match the installed sidebar release. Selected/running MX remains 6518808 / 20261012-031413-3c3b8dc9. Original Fleet registration, detail/cache bindings, GUI/installed/live acceptance and full migration gates remain open.

[Installed original Context sidebar and placement](CONTEXT-SIDEBAR.md#installed-mx-qualification--october-12): corrected runtime 65188080085323335a7c290dd5d43f5c851c0a0c, private MX 20261012-031413-3c3b8dc9, product 0.2.13, artifact 64ab34e468f045ab5e6d580366507750d8753a0c93c77b043e8c82e41576e139, selected/running. Source and ordinary Node 24.19.0 each pass 278/278 across 48 files; two ordinary packaging cases pass. Original Tab/Sidebar/All, guide capsule, independent scrolls and File Activity previews use Pi retained-data/IO with the original slow-read loading indicator. Actual installed narrow/wide/reload/file acceptance and 22,645 inventory entries pass. Eleven histories/queues, original prefixes, drafts/attachments and settings values are preserved; the temporary placement and viewport are restored. MIT DSH selection is 483 files; Apache-2.0 dsh-context is 100 (87 verbatim/13 marked). Pinned MIT picomatch 4.0.7 has reviewed notices. Complete migration/Fleet/prompt/live/privacy/public packaging/platform gates remain open; preceding qualifications below are historical checkpoints.

[Installed original Harness file previews](HARNESS-FILE-PREVIEWS.md#installed-mx-qualification--october-12): corrected runtime dacba8c341e56a3265b51d36bf6a2620c3e87de7, private MX 20261012-015903-110d1bc4, product 0.2.13, artifact 24f77f8e70136a4e32d74af7e1b47a1eb1ab044d4ab65f8bc6419ab4a0a99a5a, selected/running. Source and ordinary Node 24.19.0 each pass 277/277 across 47 files; two packaging cases pass in each tree. Original chip/sidebar/context/Insights, actual file reload, cold tab/draft restoration, maintenance veto and clearing pass with 22,630 verified inventory entries. Eleven histories/queues, old original prefixes, attachment bytes and settings remain preserved. MIT supplier selection is 482 files; Apache-2.0 dsh-context remains unchanged. Pinned MIT Zod 4.4.3 and original ISC YAML frontmatter have reviewed notices. Full viewers/shortcuts/migration/privacy/public packaging/platform gates remain open.

[Installed original Harness file references](HARNESS-FILE-REFERENCES.md#installed-mx-qualification--october-12): runtime debe8040c7a02ea958c9d5aabbf07cacff757a89, private MX 20261012-002708-3571d021, product 0.2.13, artifact 1b08c0220f3e5760e905f60430bca530645878aaaeb7412d7e1c149813da853a, selected/running. Source and ordinary Node 24.19.0 each pass 272/272 across 45 files; guarded adoption, exact roots and all 21,821 inventory entries pass. Original @file completion/chips restore exact rich drafts; installed reload/veto/clear and retained Insights reads pass without owner inference. Eleven histories/queues, prior original prefixes, attachment bytes, profile/model/speech settings remain preserved; only owned fixture draft metadata changes. Session references, click previews, full migration/privacy/public packaging/platform gates stay open.

[Preceding installed original Harness drafts](HARNESS-DRAFTS.md#installed-mx-qualification--october-11): runtime 6f6bf39071839d1e023a648247bb9ff89892b5ce, private MX 20261011-235335-2d8c7e8f, product 0.2.13, artifact 5cfd01bb69668bc52a2a5801cd1b9c7540f1fb1c6c28c9604007c38d0809f8d2, selected/running. Source and ordinary Node 24.19.0 each pass 266/266 across 43 files; guarded adoption, exact roots and all 21,792 inventory entries pass. The original composer restores unsent text/real bytes/exact receipts; dirty drafts and receiving operator requests veto shutdown. Installed reload/veto/clear and original Context/Insights reads pass. Eleven histories/queues and preceding private files/settings are preserved with classified lifecycle/title/index appends and one owned fixture receipt. Supplier/CSS/licences/dependencies/model/speech settings remain preserved; full migration/privacy/public packaging/platform gates stay open.

[Preceding installed upload maintenance safety](UPLOAD-MAINTENANCE.md#installed-mx-qualification--october-11): runtime 71c8295331e3ef6f1a3fadecdee2b3e16dde75cf, private MX 20261011-230903-26a85087, product 0.2.13, artifact a4e02988958781788a17c4e78018cbc7219c6e510e4ed41f0793584d24c3c70c, selected/running. Source and ordinary bundled Node 24.19.0 each pass 256/256 across 40 files; guarded sequential adoption, exact running roots and all 21,787 inventory entries pass. Original GUI/licences/dependencies/profile settings, eleven histories/queues and old original prefixes are preserved with classified lifecycle/title/index appends. Insights stays open for feedback. Full draft/migration/privacy/public packaging/platform gates remain open.

[Attachment upload maintenance safety](UPLOAD-MAINTENANCE.md) counts the full HTTP reception and immutable storage phase, so slow and concurrent transfers veto guarded shutdown. Source checks/build and 256/256 across 40 files pass; ordinary/installed qualification is recorded separately. Original DSH GUI, supplier licences and dependencies are unchanged; durable drafts and full migration/platform gates remain open.

[Installed original Context preferences](CONTEXT-PREFERENCES.md#installed-mx-qualification--october-11): runtime 52a0368f1f3272c8c202879ffca894eca22bbe06, private MX 20261011-224436-af6876b9, product 0.2.13, artifact d15089e3b6545205c7c55a7ec98b4d69adb035ba089e0d0e7ce7ab4a47ab7175, selected/running. Source and ordinary Node 24.19.0 each pass 251/251 across 38 files. Guarded adoption, matching Host/Native roots and the full 21,786-entry inventory pass. The original card persists seven display defaults; installed Turn/reload/chart acceptance restores Step. Eleven histories/queues and old original prefixes are preserved with classified title/lifecycle/index changes and exactly two display-only settings writes. Dependencies/native/supplier licence bodies/CSS/model/speech settings remain preserved; full Harness/migration/live/privacy/public packaging/platform gates stay open.

[Original Context preferences](CONTEXT-PREFERENCES.md) connects the supplier settings card to seven private, revisioned Pi display defaults. Unsupported Fleet/sidebar/prompt-wrapping controls remain visibly disabled; stale/unknown writes require explicit refresh and are never replayed. Source/ordinary/installed qualification follows in the guide; complete Harness and platform gates remain open.

[Preceding installed original Context Insights](DSH-GUI-ON-PI.md#installed-original-context-insights--october-11): runtime db98a93393a97f39d143295dba5db196798aef57, private MX 20261011-221239-d4a9b70d, product 0.2.13, artifact b99b5f256aee307bf4be29f74445d40ba18ce0e794657717bc6d431a79770cd0, selected/running. Source and ordinary Node 24.19.0 each pass 242/242 across 36 files; sequential guarded adoption and 21,779 installed inventory entries pass. Original Insights filters/charts/heatmap/cards use bounded retained Pi reads and reported SDK buckets; empty contexts stay unavailable. Eleven histories/queues and old original prefixes are preserved with classified title/lifecycle/index changes and no new inference/tools. Supplier licences/CSS/dependencies/native/model/speech settings remain preserved; full plugin/migration/live/privacy/public packaging/platform gates stay open.

[Original Context Insights](DSH-GUI-ON-PI.md#original-context-insights--october-11-follow-up) restores the supplier first-level overview with bounded retained Pi metadata/newest-body reads, reported SDK token buckets, original filters/heatmap/navigation and explicit unavailable data. Source/ordinary/installed qualification follows separately; full migration/plugin/platform gates stay open.

## October 11 current installed original Context dialog

[Installed original Context dialog](DSH-GUI-ON-PI.md#installed-original-context-dialog--october-11): runtime 3a112af4633d6259c1866650044a423459d45997, private MX 20261011-212056-aeaf1a5c, product 0.2.13, artifact e933bb08a2128614d8136dc35ced23a5f482609f955eb6487f2a6910bb0c19d7, selected/running. Source and ordinary Node 24.19.0 each pass 232/232 across 34 files; guarded update and 21,767 installed inventory entries pass. Original `/context` preserves Chat, recorded arguments and scoped deferred text consumption. All eleven histories/queue identities and prior original prefixes are preserved with six classified title/lifecycle appends and their index/counter updates. Supplier licences/CSS/dependencies/native/model/speech settings remain preserved; full migration/live/privacy/public packaging/platform gates stay open.

October 11 Context candidate: [Original Context slash dialog](DSH-GUI-ON-PI.md#original-context-slash-dialog--october-11-follow-up) restores the supplier dialog over Chat and deferred, revision/session/epoch-fenced token consumption. This browser-only adaptation adds no owner/RPC/dependency/OS adapter. Ordinary/installed MX qualification follows separately; complete migration and physical platform/live-provider/public packaging gates remain open.

## October 11 previous installed recorded-format projection

[Installed recorded-format qualification](DSH-GUI-ON-PI.md#installed-recorded-format-qualification--october-11) maps Anthropic, Responses and Gemini snapshots into the unchanged original Context dashboard, with exact request-local IDs, ordered fragments and explicit unavailable/opaque data. Runtime f5ff7be4d346213ef0b8dc463072261196b8c440 is selected/running in private MX release 20261011-205518-9903c1a4, product 0.2.13, artifact c6727cc06f6119aa6dc633df97b1371e191559616c33d3a3a1604b483ecd2803. Source and ordinary bundled Node 24.19.0 each pass 227/227 across 32 files; guarded immutable adoption and 21,763 inventory entries pass after GUI reads. Eleven displayed histories/queue identities and all prior original bytes are preserved, with six explicitly classified lifecycle/title appends and their counter/index updates. Synthetic new-API execution and retained installed Qwen inspection remain separate; no new owner inference/tool action occurs. Supplier/CSS/licence/dependency and model/speech settings are unchanged. Complete migration/live-provider/privacy/public packaging/platform gates stay open.

## October 11 previous installed earlier Context requests

[Earlier-request qualification](DSH-GUI-ON-PI.md#installed-earlier-request-qualification--october-11) connects the original dropdown to explicit metadata paging and a bounded older-body read without fake chart bars or borrowed contents. Runtime dd478b51c7bf4f145051185b4cc3f00d11f1d258 is selected/running in private MX release 20261011-203308-c2b28497, product 0.2.13, artifact e25b512f420703de41951e7fcb60d1c4700f84f49b6c8379aaee7d1a78cbafa1. Source and ordinary bundled Node 24.19.0 each pass 217/217 across 30 files; guarded immutable adoption and 21,761 inventory entries pass after GUI reads. All eleven histories and queue identities are preserved with no new admissions/provider requests/tools. Synthetic saved-data paging and installed retained Qwen-record inspection are separate evidence. Apache-2.0 originals/CSS/licences remain preserved with five marked adaptations; DSH MIT sources/dependencies and model/speech configuration are unchanged. Full migration/privacy/public packaging/platform gates remain open.

## October 11 previous installed Context argument fidelity

Tested runtime **1bc456008b06eb8642b5139bfefeed5537a37f81** is selected **and running** in private MX release **20261011-195826-1738f137**, product 0.2.13, artifact **9e5496e5709ab20d2096d3a062cca4ad88db4b78c25538ec050c180e84c77ac3**. Source and fresh ordinary bundled Node 24.19.0 each pass **210/210 across 30 files**, zero failures/skips/cancellations, prepared QtTest/two workers/unchanged deadlines. Normal guarded immutable update/stable Host and Native launch and all **21,761 inventory entries** pass. Running roots/Node match selection; Native is online/model-ready/idle. All eleven histories and queue identities are preserved, with zero new conversations/admissions/provider requests/tools. Production/model router/model and speech settings remain preserved.

[Context argument qualification](DSH-GUI-ON-PI.md#installed-context-argument-qualification--october-11) records exact provider-call arguments in the unchanged original dashboard, the synthetic fresh-Host no-replay fixture and actual installed retained Qwen read record at 513×715. This is read-only projection glue; supplier/CSS/licences/dependencies are unchanged. The original tool-result card remains selected for MX feedback. Full context/plugin/P0/P1 migration/privacy/public packaging/platform gates remain open; DSH stays available and further platforms stay deferred. Earlier candidates below are historical checkpoints.

[Context argument qualification](DSH-GUI-ON-PI.md#installed-context-argument-qualification--october-11) restores exact provider-call arguments in the original dashboard. Source/ordinary 210/210 and private MX selection 1bc4560 / 20261011-195826-1738f137 are qualified separately from full migration/platform acceptance; all eleven histories are preserved. Synthetic fresh-Host execution and installed retained Qwen-record reads start no replay. Supplier/CSS/licences/dependencies and the single Pi owner are unchanged; all remaining context/migration/public packaging gates stay open.

## October 11 previous installed original Settings

Tested runtime **3d77cdb8412a3b3750565f1c517d06a3c6c12c4c** is selected **and running** in private MX release **20261011-193147-eb68a2a1**, product 0.2.13, artifact **8668ec430afc78782fd9c215b087911ac48f13f4a0c25bedf27fd97d7f5348b3**. Corrected source and fresh ordinary bundled Node 24.19.0 each pass **206/206 across 30 files**, zero failures/skips/cancellations, prepared QtTest/two workers/unchanged deadlines. Normal immutable guarded update and stable Host/Native launch succeed; both running roots match selection, Host uses its selected bundled Node and Native is online/model-ready/idle. The full **21,761-entry** inventory passes after installed GUI reads. All eleven histories and queue item identities are preserved, with zero new histories/admissions/provider requests during both Settings adoptions/inspection. Production selection/model router and model/speech/GPU/context/concurrency/precision settings remain preserved.

[Installed Settings qualification](DSH-GUI-ON-PI.md#final-installed-settings-qualification--october-11) records original navigation/Appearance, actual settled empty-MCP Escape correction, provider-free Context access, fixture/live distinctions, retained first-candidate failure and verified redundant-assembly retirement. The retained Context dashboard is selected for feedback. Full Settings/GUI/Harness/migration/public packaging/platform gates remain open and further platforms stay deferred. These qualification-only documentation edits change no runtime or selected bytes; preceding candidates below are historical checkpoints.

## October 11 empty-MCP Settings correction source

[Installed follow-up](DSH-GUI-ON-PI.md#installed-settings-follow-up--first-candidate) reproduces Escape escaping the empty MCP dialog after initial control loading drops focus to body. The existing Pi handler restores Done focus; the strengthened real Host/Chromium fixture waits for settled empty-catalog state. Final source again passes **206/206 across 30 files**, zero failures/skips/cancellations, with unchanged workers/deadlines/prepared QtTest. Supplier/CSS/locked dependencies remain unchanged. Corrected ordinary/installed acceptance follows; a275c43/20261011-192032-e30df476 is retained, never patched. Full Harness/settings/migration/public packaging/platform gates remain open and further platforms remain deferred.

## October 11 original Settings source qualification

The [copied Settings shell](DSH-GUI-ON-PI.md#original-settings-shell--october-11-follow-up) and scoped Pi handlers pass **206/206 across 30 files**, zero failures/skips/cancellations, prepared QtTest/two workers/unchanged deadlines. Build/type/source-hash/graph/notice checks pass. Source selection is 404 MIT DSH files; the 86-file Apache dashboard remains unchanged. The foreground Escape regression is reproduced and corrected without changing supplier files or CSS. Ordinary/installed acceptance follows separately; 65b0a49 / 20261011-184609-8cac1bd0 remains selected until guarded adoption. Complete settings/GUI/migration/public packaging/platform gates remain open and further platforms are deferred for MX feedback.

[Original Settings qualification](DSH-GUI-ON-PI.md#final-installed-settings-qualification--october-11) records the copied MIT shell, scoped Pi handlers and corrected empty-MCP focus. Source, ordinary and installed evidence remain distinct; full Harness/migration/public packaging/platform gates stay open, with further platforms deferred for MX feedback.

## October 11 current installed original question controls

Tested runtime **65b0a498e93d8453062f63eaf9e0806101f39fed** is selected **and running** in private MX release **20261011-184609-8cac1bd0**, product 0.2.13, artifact **8c9c01c8e3d53a384c63bbc2211ab0f545bb1568fbdacbc06cbcaaf780a16615**. Source and fresh ordinary bundled Node 24.19.0 each pass **203/203 across 27 files**, zero failures/skips/cancellations, prepared QtTest/two workers/unchanged deadlines. Guarded ordinary adoption/stable Host and Native launch succeed; roots match selection and Native is online/model-ready/idle. The full **21,742-entry** inventory passes before and after GUI reads. All eleven baseline histories and queue identities are preserved, with zero new histories/admissions/provider requests during adoption/inspection. Production selection/model router/model/speech/GPU/context/concurrency/precision settings remain preserved. The original Context dashboard is reopened on the retained Qwen demonstration for feedback.

[Original question qualification](PI-QUESTIONS.md#installed-mx-qualification--october-11) distinguishes actual SDK/browser synthetic execution from installed live-provider questions, which remain unqualified. The separate visual fixture verifies original Take time/confirmed waiting/Submit at the normal wide browser size; narrow 513×715 coverage is automated. The fixture settles one answer through two requests and is closed cleanly. No supplier/CSS/dependency/licence/native/Node bytes change. This subsequent qualification documentation changes no selected/runtime bytes. Every complete Harness/command/question/plan-review/migration/privacy/public-packaging/platform gate remains open; further platforms stay deferred. Earlier candidates below are historical checkpoints.

## October 11 original question controls source candidate

[Original question controls](PI-QUESTIONS.md) replace no-op bindings with canonical revisioned foreground waiting, client-specific focus leases, exact-scope replies and per-conversation answer drafts. Supplier components/CSS and dependencies/licences are unchanged. Source qualification is recorded below once the final 27-file cohort settles; ordinary/installed acceptance follows separately. Existing installed Compact runtime 64d0d4b / 20261011-180640-ae7c817e remains selected until guarded adoption. Live-provider questions, complete question/plan-review flows and all Harness/migration/public packaging/platform gates remain open; further platforms stay deferred. Final source passes **203/203 across 27 files**, zero failures/skips/cancellations, prepared QtTest/two workers/unchanged deadlines; ordinary and installed qualification follows separately.

## October 11 current installed original Compact

Tested implementation **64d0d4b15cd0cde2c04dfec197b702b7e2a169f1** is selected **and running** in private MX release **20261011-180640-ae7c817e**, product 0.2.13, artifact **99cb8a756ba55024840b73a1e54451daa95bb6d34aaa3c354d9f14640b2c3306**. Normal guarded immutable update/stable Host and Native launch succeed; both running roots match selection and Native is online/model-ready/idle. Full **21,741-entry** inventory passes after GUI inspection. Final source and ordinary bundled Node 24.19.0 each pass **197/197 across 25 files**, zero failures/skips/cancellations, prepared QtTest/two workers/unchanged deadlines. All eleven histories and queue item identities survive the final adoption unchanged. Across the complete increment, the original ten histories are preserved and one separate empty demonstration adds two failed SDK compaction receipts, zero provider requests/user admissions/native summaries. The original ninth Compact row, bare command, visible refusal and corrected attempted-versus-confirmed dashboard display are verified at normal 513×715. The retained Qwen Context example remains selected for feedback; reads/reopens add no inference. Production/model router/model/speech settings remain preserved.

[Installed qualification](PI-COMPACTION.md#final-installed-qualification--october-11) records exact synthetic/live scope, retained failures, supplier completion-label correction and the disk-capacity staging refusal/recovery. SDK success/Stop/crash are synthetic-provider qualifications; a successful live Qwen manual summary remains unqualified. All supplier/dependency/licence/native/Node bytes stay unchanged. This qualification-only documentation changes no runtime or selected artifact. Complete command/Harness/public packaging/platform/migration gates remain open; further platforms stay deferred. Earlier candidates below are historical checkpoints.


## October 11 confirmed Compact marker candidate

[Confirmed dashboard markers](PI-COMPACTION.md#confirmed-dashboard-markers--october-11) exclude failed/aborted/unconfirmed attempts from the original supplier seat that asserts completion. Attempt versus confirmed counts stay in the existing coverage notice; every attempt remains in raw records. The original marker translation states that removed-message count is unavailable. Fresh source and ordinary bundled Node 24.19.0 each pass **197/197 across 25 files**, zero failures/skips/cancellations, prepared QtTest/two workers/unchanged deadlines. Supplier files/CSS/licences and all dependencies/native/Node hashes are unchanged; all 475 compiled files match. Final installed qualification follows separately; e7079e4/20261011-175646-9263edad and preceding candidates are retained. Full command/Harness/public packaging/migration gates remain open and further platforms stay deferred.


## October 11 Compact refusal correction candidate

[Manual Pi compaction](PI-COMPACTION.md#installed-refusal-follow-up--october-11) records the initial installed original ninth row and its empty-session refusal gap. The corrected binding uses the existing original dialog for failed receipts and exposes the original tabs/disclosure while an empty session's compaction is pending, busy or uncertain. Fresh source and ordinary bundled Node 24.19.0 cohorts each pass **196/196 across 25 files**, zero failures/skips/cancellations, prepared QtTest/two workers/unchanged deadlines. Actual SDK success/cancellation/crash and actual Chromium Compact/empty refusal pass; component-only unknown acknowledgement is explicitly distinguished. All 475 compiled files match; dependencies/licences/native hashes/Node and supplier bytes remain unchanged. Corrected installed acceptance follows separately; initial 4d73af7/20261011-174439-ae5dc4bc remains preserved. Complete command/Harness/public packaging/migration gates stay open and further platforms are deferred.


## October 11 original Compact candidate

[Manual Pi compaction](PI-COMPACTION.md) binds the original ninth command row to supported `AgentSession.compact()` with durable operation identities, scoped cancellation, native-boundary verification and unknown/no replay. Summary requests are separately observed; the existing copied Context dashboard labels the summary-input boundary and SDK estimates. Source qualification passes **195/195 across 25 files**, zero failures/skips/cancellations, prepared QtTest/two workers/unchanged deadlines. No supplier files/CSS/licences or dependencies change. Ordinary bundled Node 24.19.0 also passes 195/195; installed acceptance follows separately; the preceding installed original command menu is preserved below. Full Harness/platform/migration gates remain open and further platforms stay deferred.


## October 11 current installed original command menu

Tested implementation **d6010d040f4533ced34f1da8453a1c15c42bcdbf** is selected **and running** in private MX release **20261011-170722-5dfb555f**, product 0.2.13, artifact **32f6005e9b8506c77bed6f92eb7591e7af2e4e7a87eca5809f729e5b73e10c36**. Normal guarded immutable update/stable Host and Native launch succeed; both running roots match selection and Native is online/model-ready/idle. Full **21,737-entry** inventory passes after GUI reads. Source and final ordinary bundled Node 24.19.0 cohorts each pass **139/139 across eighteen files**, zero failures/skips/cancellations, prepared QtTest/two workers/unchanged deadlines. All ten histories and queue item identities are preserved, with zero new admissions/provider requests. Actual installed original eight-row menu, `/con` filtering/Tab-to-Context and model-popup current Qwen highlight/Escape pass; the current model is not changed. Context remains selected for owner feedback. Production selection/model router/model and speech settings remain preserved.

[Installed scope and retained failures](DSH-GUI-ON-PI.md#installed-original-command-menu-qualification--october-11) distinguish copied MIT menu source, same-byte dependency hoisting and the still-open public Debian Sharp gate. This qualification-only documentation changes no runtime or selected artifact. Complete command/Harness/migration/platform gates remain open; further platforms stay deferred. Preceding candidates below are historical checkpoints.


## October 11 original command menu candidate

The [original DSH command menu](DSH-GUI-ON-PI.md#original-command-menu--october-11-follow-up) replaces the simplified popup with copied MIT menu/controller/grouping/model-popup source. Eight existing Pi actions, slash filtering, keyboard selection, scoped model choice and draft/attachment/Escape guards are connected. The 28 new files bring the supplier selection to 386; all preceding hashes, visual CSS, licences and dependencies remain unchanged. Source qualification passes **139/139 across eighteen files**, zero failures/skips/cancellations, prepared QtTest/two workers/unchanged deadlines. Retained fixture failures and explicit missing commands are in the guide. Ordinary/installed acceptance remains pending for this candidate; the installed 39b9262 release below is preserved. Full Harness gates remain open and further platforms stay deferred.



## October 11 current installed original live Trajectory

Final tested implementation **39b92629ba51bccdeb81018960ef3ee4bd11427e** is selected **and running** in private MX release **20261011-161859-071bde6e**, product 0.2.13, artifact **7c20d7ae1470bcde24f7c9d1ac57f724c2ee21f1dfd05e6551c4515425b56368**. Normal guarded immutable staging/activation and stable Host/Native launch succeed; both running roots match selection and Native is online/model-ready/idle. Full **21,671-entry** inventory passes after original GUI/detail/Context reads. Corrected source and ordinary bundled Node 24.19.0 cohorts each pass **135/135 across seventeen files**, zero failures/skips/cancellations, prepared QtTest/two workers/unchanged deadlines. All ten histories and queue item identities are preserved by the correction update. Compared with the original nine-history baseline, there is exactly one new Qwen demonstration with one human admission/one provider request/one final reply, no tools and the same explicit model as the earlier attachment demonstration. The correction's saved-response reopening causes no inference or replay. Production selection SHA-256 remains cb426b4a2daa960f66533f28fb2b164385c243c1ba53fc18e61ca33fb4256be7; model router and model/speech/GPU/context/concurrency/precision settings remain unchanged.

[Installed detail](DSH-GUI-ON-PI.md#installed-live-trajectory-qualification--october-11) records growing original output, restored completed timing, preserved Context and retained failures. The Context tab is selected for feedback. This qualification-only documentation changes no runtime or selected bytes. Full Harness gates remain open and further platforms remain deferred. Preceding candidates below are historical checkpoints.


## October 11 original live Trajectory candidate

The first immutable installed candidate (9e33a0b / 20261011-160742-76cca811) shows local Qwen text growing in the original Trajectory, preserving nine histories and adding one one-request demonstration. Its completed detail reveals missing final timing. The corrected projection retains exact observed generation boundaries and again passes source 135/135; the corrected ordinary bundled-Node cohort also passes 135/135, with final installed acceptance following separately. The SDK timestamp is not used as a completion clock. [Retained failures and scope](DSH-GUI-ON-PI.md#original-live-trajectory--october-11-follow-up) explain live-only chunks and the private proof preparation.

The [original live Trajectory binding](DSH-GUI-ON-PI.md#original-live-trajectory--october-11-follow-up) now supplies growing text/reasoning, exact request linkage and unresolved root SDK tool starts to the copied DSH view without changing supplier source/CSS or adding dependencies. Source qualification passes **135/135 across seventeen files**, zero failures/skips/cancellations, prepared QtTest/two workers/unchanged deadlines. Old unidentified chunks never inherit request timing, final output replaces deltas, and missing-final Stop stays visibly interrupted. Tool start precedes validation/approval; no external effect is inferred. Tool-argument/nested streaming and full Harness gates remain open. The ordinary bundled-Node artifact also passes 135/135, with all 472 compiled files matching source and production dependencies/licences unchanged. Installed acceptance will be recorded separately; the preceding selected Context dashboard remains preserved below. Further platforms stay deferred for MX feedback.

## October 11 original context dashboard

The owner requested the previous [dsh-context dashboard](DSH-GUI-ON-PI.md#original-context-dashboard--october-11-follow-up). Public 0.68.1/2c8095c source is Apache-2.0, not MIT; 86 supplier files/three prominently marked adaptations preserve original presentation and notices. Read-only Pi glue binds recorded payloads/usage to the Context cards/charts/browser; external registry/price checks are disabled, unavailable skill/fleet/timing data is explicit, and repeated polling is bounded to eight eligible bodies. Raw provider/provenance/native records remain under a disclosure. Initial source and ordinary bundled Node 24.19.0 cohorts each pass 131/131 across seventeen files with prepared QtTest/two workers. All 472 compiled files match; 19,160 production dependency files/131 npm instances and Node remain unchanged, with 723 licence files including the dashboard. Installed inspection then exposes snapshot identity reuse needing correction; the corrected source and ordinary cohorts each pass 132/132. The identity candidate preserves exact common message prefixes and request-specific reordering, clarifies model-duration labels, and includes explicit compiled modification notices. Final installed qualification follows below; the preceding selected attachment preview below is preserved. Upstream overview/Fleet/sidebar/modal/settings and complete Harness/platform gates remain open.

Final tested implementation **4cab447705789369cfa97ee2063586ba14a480d6** is selected and running in private MX release **20261011-154116-43c10051**, product 0.2.13, artifact **ce80d1d00ebb79df121f5097eff70fc366e0f076375de80a7a64e2e23bb6f772**. Normal guarded immutable update uses the artifact’s own Node 24.19.0; Host entry and native module root match the selection, native is online/model-ready, and the complete **21,670-entry** inventory passes after UI/history reads. Source and ordinary bundled cohorts each pass **132/132 across seventeen files**, zero failures/skips/cancellations, prepared QtTest/two workers. All eight baseline histories and queue item identities are preserved, with no provider request after the baseline. One new empty history reached during a batched selection/collapse check is retained with zero user admissions/requests; current total is nine. Production selection/model-router and model/speech settings remain unchanged. This is the copied Context dashboard qualification, with the upstream overview/Fleet/sidebar/modal/preferences and complete Harness/platform/release gates still open. [Installed detail](DSH-GUI-ON-PI.md#installed-context-dashboard-qualification--october-11) records request-selector/continuity/raw-provenance acceptance and retained preparation failures. This qualification-only documentation changes no installed bytes.

## October 11 original attachments

The original DSH picker/cards/rail/drop overlay/image viewer now bind to Pi. Thirteen verbatim GUI files bring the selection to 358; twelve separately selected pure public MIT storage/codec modules have import-path adaptations only. Private immutable files/images and exact-session receipts preserve references through queue/Stop/restart, reject foreign authority and retain unknown admission without retry. Images use the supported public SDK image options; generic files use actual SDK file-tool access. Source and ordinary bundled cohorts each pass **127/127 across sixteen files** with prepared QtTest/two workers. [The GUI guide](DSH-GUI-ON-PI.md#original-attachments--october-11-follow-up) records retained failures, bounds, browser-memory draft scope and remaining gaps. Sharp 0.35.5/libvips 1.3.4 add exact native objects and their original Apache/LGPL notices; 131 production package instances/19,160 dependency files/719 license files are inventoried. Complete linked-source/rebuild and public-binary gates remain open. Tested implementation **9b74f88f8cdb98394012ecec6cef52397f3c2f5c** is selected and running in private MX release **20261011-145640-7322f8c1**, artifact **d08ce2b892fe9e12adbe22059c5c0ff2b2dfe0e614564f6eb8493f05989293ad**, product 0.2.13. Normal guarded immutable adoption succeeds; Host/native online/model-ready roots and full inventory match after startup/request. Installed original File/cards/image viewers and local Qwen file reading/image admission pass; the retained Qwen description adds an absent black border, so perfect vision accuracy is not claimed. Original Trajectory retains names/dimensions/counts, two requests and the read result. All five prior histories are unchanged; seven histories now include one new empty conversation and one completed attachment check with one user admission/two requests and no replay. Production selection/model-router and model/speech settings remain unchanged. This qualification-only documentation changes no installed bytes. The preceding immutable artifacts remain preserved. Full Harness completion stays active and further platforms remain deferred for MX feedback.

## October 11 original session controls

The owner-directed copied DSH GUI now binds original Pin/Unpin, Rename, Fork, Archive/Undo/Unarchive, archived filters and Stop-and-archive dialogs/notices to Pi. Five verbatim public menu/hover/notice files bring the supplier selection to 345; all preceding 340 files and CSS remain unchanged. Pin/archive use private revisioned presentation metadata; archive preserves logs/files, pauses continuation and requires confirmation for owned turns/jobs/improvement/MCP work. Unknown producer settlement remains unarchived; Stop never cancels a foreign owner. Actual public-SDK/Chromium source and ordinary bundled cohorts each pass **121 cases across fourteen files**, zero failures/skips/cancellations, two workers/unchanged deadlines. All 428 dist files match; 19,088 production dependency files, 709 existing license files and Node remain unchanged. [The GUI guide](DSH-GUI-ON-PI.md#original-session-controls--october-11-follow-up) records retained failures, scope and remaining compatibility gaps. An installed Fork check catches a missing-time `null` rendered as 1970; independently authored projection now supplies the original supported `undefined` sentinel. Both complete 121-case cohorts pass again after the correction. Tested corrected implementation **3de5c5311935c4023b370bc7b135765fa0f78da2** is selected and running in private MX release **20261011-141950-181c6f42**, artifact **7a7a8a109ccdced4756b4c659bc0c7b1990e54dff88628bc701f942e03a5a850**, product 0.2.13. Normal immutable update/guarded idle shutdown succeeds; Host/native online/model-ready roots match, and full inventory passes after original controls and private metadata mutations. Four prior histories remain unchanged; one retained archived fork has zero provider requests. Corrected adoption preserves all five histories/request counts. Original menu/long configured model label are checked at narrow and 1440×1000 sizing, then the viewport is reset. Production selection/model-router and model/speech settings remain unchanged. [Installed qualification](DSH-GUI-ON-PI.md#current-installed-original-session-follow-up--october-11) records exact control scope and retained manual/test preparation failures. This qualification-only documentation changes no runtime or selected bytes. Full Harness completion remains open and further platforms are deferred for MX feedback.

## October 11 original workspace controls

The original DSH Rename/Delete registration dialogs and ordering callbacks now bind to private revisioned Pi workspace metadata. Directory selection creates exactly one conversation and survives Host refreshes through stable adapter callbacks. Removal preserves directories/history and durable tombstones; read-only inspection cannot read or mutate the global registry. Source and ordinary bundled MX cohorts each pass 84 cases across eight files, zero failures/skips/cancellations, including original rendered dialogs, no inference/replay, CAS failures and actual Host restart. [The current GUI guide](DSH-GUI-ON-PI.md#persistent-original-workspace-controls--october-11-follow-up) retains failures and the distinction between Host ordering/rendering and physical drag acceptance. Supplier GUI/CSS/dependencies and approved Native/Browser surfaces are unchanged. Tested implementation **f89371bdb7c8589653a8a2350a640a91edf87188** is selected and running in private MX release **20261011-132906-51b57282**, product 0.2.13, artifact **dd76ae454642839792e05a481a3f600718b8c420eaa949f8e4635faee94eb2cd**, adopted through the normal updater after guarded idle native/Host shutdown. Host entry and native online/model-ready window match the selected root; full immutable inventory passes after browser/native startup and workspace rename. The installed original Rename dialog persists **MX Linux preview** after reload, and its path editor retains the chosen preview directory across Host refreshes. The prior clean chat still has one user admission/two assistant steps; no new inference or resend occurred. Production selection/model-router and model/speech configuration remain unchanged. All 425 build-output files match source; 19,088 production dependency files, 709 existing license files and bundled Node remain unchanged. This qualification-only documentation changes no runtime or selected bytes. Full Harness completion is still open; further platforms remain deferred for MX feedback.

## October 11 original public DSH GUI — preceding qualification

The owner rejected the custom standalone GUI and explicitly requested copying the original MIT DSH interface before improving it. [Original DSH GUI on Pi](DSH-GUI-ON-PI.md) records the selected public d743267 source, 340 hashed files, original visual components/CSS, Pi prop/data bindings, 95 bundled npm notices and outstanding compatibility gaps. The default Harness is now that copied GUI; the former interface remains at /inspection for advanced controls. No DSH owner, Cordis or account/analytics runtime is bundled. Native/browser-extension approved interfaces and production selections remain unchanged.

Tested implementation **fe5edae3c44c1905692afc3f63fe3688f7fb249e**: source browser/Host checks pass within the documented scope after correcting missing QtTest preparation; final ordinary bundled Node 24.19.0 assembly passes 77 cases, zero failures/skips/cancellations. Its 422 compiled files match source, and all 19,088 production dependencies, 709 existing license files and Node remain unchanged. Selected and running MX preview **20261011-125858-2e384fa5**, product 0.2.13, artifact **d1943d2f1cbae906f06d3277d22f90dc560bfb04105843a4ebec75b811d32899** is adopted through the normal updater. Actual final local Qwen read, original Trajectory details/schema/timing, Context composition and unchanged interruption-history count pass; native reports online/model-ready at the same selected root. Full inventory passes after startup/request. The production selection and model-router process remain unchanged. See the guide for the retained first maintenance double-request refusal, scoped live Stop/reopen evidence and compatibility gaps. This qualification documentation changes no runtime/installed bytes. Preserve DSH and prior immutable artifacts; do not claim complete backend parity or full Harness completion. Further platform implementation stays deferred for MX feedback.

## October 11 MX Linux first

The owner has directed a usable local MX Linux preview and hands-on refinement before further Windows, macOS or other Linux distribution implementation. Follow [the preview guide](MX-HARNESS-PREVIEW.md). This PC is MX 25.3 KDE x86-64/Debian 13. A stable launcher and separate XDG profile/immutable update selection preserve the production installation. Native workspace and Linux dictation state are explicitly isolated as well. No production data/Hindsight configuration is imported, and existing Qwen/Breeze/GPU/context/concurrency/precision/ASR/VAD settings are not changed.

Runtime implementation **0ab56432af22ec88a5b5e65e92561ab881f0c5be** passes the final broad Linux source run: **834 cases/828 passes/six explicit optional/platform skips**, zero failures/cancellations, two workers/unchanged deadlines. The corrected ordinary bundled-stage core cohort passes **100 cases across nine files**, zero failures/skips/cancellations, four workers. All **351 compiled files** match source; **19,088 dependencies/709 license files** and bundled Node remain unchanged. Actual installed Qwen file reading, successful Context/request/usage and original tool-payload inspection, streaming Stop marked ABORTED and a subsequent clean chat pass. Native rendering and actual online/model-ready startup pass. Full voice/live-service/data-migration/platform acceptance remains separate; the complete Harness goal stays active.

The preview's complete inventory guard detects two generated fixture screenshots added by the first staged test command. Existing artifact bytes are unchanged; the refused artifact remains preserved. The test now saves under its temporary profile and qualifies against an unselected assembly. A clean replacement is staged and adopted through the existing updater. Selected **and running** release `20261011-114448-64dfa454`, product 0.2.13, implementation `66574c091382769bf3b02d4b49457bddda256022` (sourceRef `66574c0`), artifact SHA-256 `f57caf72c5fa2c18337187d16f3d69f160e3e3848f2b6584a8dc7aac4507b76d`. Stable launcher/source/selected bytes match; actual Node entry and native online/model-ready window match the selected root. Complete inventory still passes after both starts and a fresh successful request. The native workspace/dictation/config paths are private; the production selection hash and existing model-router process remain unchanged. A clean demonstration reopens without replay. All test handles settle and the unused Qt alias is removed; only the preview Host/window remain for feedback. The following qualification documentation commit does not change runtime bytes or the installed selection. Retained failed broad/test-preparation results and the final passing scopes are in the preview guide. DSH and the production selection remain available; this is not a complete replacement or public binary release.

Historical fc0a5b1 passes 831 source cases/825 passes/six skips and ordinary stage 25 with 316 cases/312 passes/four Windows skips, all zero failures/cancellations. Its focused actual Windows x64/ARM64 runs are terminal failures in the broader Host job gate. No run was restarted or cancelled; further Windows implementation is deferred, with failures retained.

## October 11 parsed-provider scheduling candidate

At product **`3dc4f3979ce755ddb76d138dc1657eb2dcd30500`**, the actual public-SDK scheduling regression passes on both [x64](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38126674034/job/114432363113) and [ARM64](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38126674034/job/114432363375). Eight shell-helper cases, four relay cases and the prepared-memory/private Host baseline also pass. The held-worker Stop test now receives its RPC replies on both kernels, but fails because the unchanged five-second producer-settlement bound yields `unknown` rather than the expected confirmed cancellation. The full cohort is not run. This narrows the failure; it does not qualify Stop or authorize treating unknown as cancelled.

That implementation passes Linux full source **830 cases/824 passes/six explicit optional/platform skips**, zero failures/cancellations. Ordinary unselected stage 24, bundled Node 24.19.0/four workers, passes **315 cases/311 passes/four Windows skips across 61 files**. All **348 compiled files** match source; production dependencies/licenses/Node/lock/distribution/native records remain identical to stage 23 (19,088 dependency files, 709 license files, 126 npm instances/four native components). These results belong to the message-event scheduling implementation.

The provider can parse ahead of a normalized consumer that yields. The shared scheduling extension now also awaits the public `provider_stream_event` hook, before each parsed event is normalized. Pi's supported OpenAI stream adapter awaits this hook. A second actual-SDK/local HTTP regression sends sixteen buffered events: message hooks alone allow fifteen pending deltas; with parsed-provider scheduling, the pending normalized backlog is bounded at two in this fixture, and all sixteen deltas/exact final text still arrive. Both common regressions pass locally. This is a bounded fixture observation, not a universal provider guarantee. Custom providers that omit this public hook retain message-level fairness only. Checkpoints, original retention, cancellation deadlines and unknown/no-replay semantics remain unchanged.

The held-worker test now prints only structural native-message/last-stop-reason and receipt-count diagnostics on unconfirmed settlement. It preserves the original cancelled assertion and all deadlines. Fresh broad source, ordinary stage and actual Windows qualification remain required for this increment. Complete live/physical/assembled/installed/platform/privacy and migration gates remain open; DSH and selected releases remain preserved.


## October 11 buffered-stream scheduling candidate

The prepared-dependency diagnostic revision **`dabc7fa19be9e5f02eeef122e6aa6ddad3eca7cf`** passes eight shell-helper cases, four relay cases and the private Host baseline on both [x64](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38126169665/job/114430877824) and [ARM64](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38126169665/job/114430877979). The real private memory companion is prepared and authenticated cleanup succeeds. The held-worker parent Stop case still fails on each with the unchanged 30-second `session.job` deadline; the full cohort is consequently not run. Memory preparation alone did not correct streaming progress.

Twenty protected synchronous writes take 2,646 ms on x64 (128–144 ms each) and 3,187 ms on ARM64 (155–177 ms each); twenty reads take 2,508 ms and 2,896 ms respectively. The queued event-loop callback waits 5,155 ms and 6,084 ms over those write/read loops. These are scoped fixture calibration results, not representative performance measurements. The held provider emits a delta every 100 ms. Public SDK source confirms that buffered events await extension hooks while synchronous public subscribers do not yield the event loop.

A shared independently authored scheduling extension now awaits Node `setImmediate` at public `message_update` and `message_end` hooks for Native, Browser, delegated and desktop-specialist Pi sessions. The event loop can service RPC and Stop between buffered events. Existing listeners and synchronous durable checkpoints still finish before the next event; no output batching, deadline increase, SDK patch, private entry, dependency or additional owner is introduced. This is a fairness correction candidate, not a claim that all Windows timeouts have one cause.

The actual public-SDK regression prebuffers sixteen independent provider deltas. Without the hook, queued callbacks all observe the final checkpoint; with it, each callback observes its completed delta checkpoint before the next delta. One provider request and exact final content are preserved. Prepared Linux source passes that regression plus 41 existing registry/delegation/desktop cases, with no failures/skips/cancellations. Fresh Windows, broad source and ordinary staged results remain required. All complete migration, live, physical, assembled, installed, platform and privacy gates remain open; DSH and selected releases are preserved.


## October 11 Windows Host baseline qualified; streaming still fails

At **`9188fa73dad02fbc7c00c774b8f797be245b8ddc`**, actual x64 and ARM64 both pass eight shell-helper cases, four direct/cross-runtime relay cases and the one-case private Host baseline. Authenticated diagnostics confirm the fixture's real memory companion and supervisor are observed and gracefully drained; no workspace removal/registration alias failure remains in these runs. Complete [x64](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38124822832/job/114426900851) and [ARM64](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38124822832/job/114426900669) Node command/delegation cohorts each finish **26 cases/16 passes/ten failures/no skips or cancellations**. This is passing baseline/cleanup evidence and failed broader integration evidence, not full Windows qualification.

Detailed TAP shows cold-memory lease warnings failing unchanged empty-stderr assertions, alongside actual child/goal/progress deadlines and 30-second session.job RPC failures during held/looping workers. Private cleanup succeeds after those failures. The record adapter currently performs a synchronous isolated Python operation for each durable update; streaming output saves on every delta. A contribution from that I/O is an inference pending calibration, not a proved sole cause or a corrected producer.

Windows fixtures now prepare their **real isolated memory companion** and verify its read-only description before starting the Host, so job/delegation qualification uses an explicit prepared dependency. Existing assertions and production/test deadlines stay unchanged. Cold first-install/live memory remains an independent open gate. The focused workflow records actual protected write/read latency and event-loop yield delay, then runs the existing held-worker parent Stop case before the full cohort. This diagnostic increment changes no product behavior, provider/model/speech/GPU configuration, SDK entry/loop, UI or installed selection. The eleven-case Linux delegation cohort passes; fresh Windows results remain required. Full migration/assembled/physical/installed/platform/privacy acceptance remains binding, and the Harness goal remains active.


## October 11 Windows private companion cleanup candidate

The direct relay cohort at `075933feb82c7e31b4bec9c3c929490edb6c189f` passes all three actual-kernel cases on both [x64](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38123834479/job/114424155208) and [ARM64](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38123834479/job/114424155294): binary delivery/client separation, invalid control and parent EOF. Both subsequent Host baselines still fail the workspace `EBUSY` cleanup hook. The fourth Node-owner lease case introduced at `7c0c9600f2a727b853007ef9cdce7d23d2d1310e` remains under qualification; no passing cross-runtime result is inferred from Python EOF.

Source inspection finds a separate relevant lifetime: automatic memory may start the managed Windows supervisor, which intentionally survives the Pi Host. Its startup inherited the caller's workspace. The supervisor now starts in its application root. The independent plan fixture also observes and gracefully drains only its explicit private companion graph before deleting that fixture. Existing kernel peer/image/root checks, held observation handles, startup exclusion, reservations and durable commit-intent/exited checkpoints protect this cleanup. It refuses unexpected DSH/voice/application work and never uses a saved PID kill or installed user profile. A known busy refusal can retry only after confirmed reservation release; unknown mutations are never resent. Diagnostics report observed/drained component names. This is a candidate ownership correction, not yet the proved sole cause of preceding failures.

The unchanged eleven-case Linux actual Host/SDK delegation cohort passes after fixture changes. Supervisor tests pass six portable cases and explicitly skip two real-Windows cases; Python/JS syntax and authored whitespace pass. No Pi SDK/private entry, second owner, dependency, native binary, model/speech/GPU or approved UI change. Fresh source/assembled/physical/installed/platform/privacy evidence and the full accepted migration remain required. DSH, selected releases, canonical dirty main and historical/private work are preserved; the Harness goal remains active.


## October 11 Windows Host qualification and diagnostic gate

Product source **`0240bc235561005604650d20ca10e42d9c59bb43`** passes prepared Linux full-source Node **829 cases/823 passes/six explicit optional/platform skips**, zero failures/cancellations. Ordinary unselected stage **22**, bundled Node **24.19.0**, four workers and unchanged deadlines, passes **314 cases/310 passes/four Windows skips across 60 files**. All **345 compiled files** match source; **19,088 dependency files**, **709 license files**, bundled Node/lock/distribution/native records match stage 21, retaining **126 npm instances/four native components**. These results qualify the Linux integration scope, not Windows transport or installed acceptance.

The actual [Windows source run](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38122374145) at that product revision reaches its 15-minute job limit on both architectures. The eight shell-helper kernel cases pass again on each architecture. Six registry cases report passes and eleven delegated Host cases report failures on each; the Windows command and framing files remain interrupted. There is no complete Node result or passing Host qualification. The spec reporter did not emit detailed failures before interruption. Both jobs are terminal; neither was manually restarted or cancelled. This supersedes the preceding pending status without assigning an unproved cause.

The focused workflow now separates kernel evidence, a private Host baseline, and the full command/delegation suite. TAP emits detailed failures promptly, and the independent fixture attaches only the RPC operation name to errors, never request/profile contents. No product behavior, timeout, dependency, native binary, SDK owner or approved UI changes in this diagnostic increment. The unchanged eleven-case Linux delegation cohort passes after the fixture adjustment. Fresh exact-head Windows evidence remains required. Full accepted migration, assembled/physical/installed/platform/privacy gates remain binding; preserve DSH, selected releases, dirty canonical main, historical/private work and explicit model/speech/GPU placement.


## October 11 Windows Pi Host correction candidate

The focused source Windows workflow found a genuine platform gap at `26528e9b2e1155b50e8610d66989761944b1b393`: Pi main bound a POSIX filesystem endpoint, and Node private records had no kernel ACL implementation. The x64 cohort had 26 cases/10 passes/16 failures/no skips; helper kernel tests still passed. The [owning correction guide](PI-WINDOWS-HOST.md) records the authenticated named-pipe relay, per-client bounded data framing and EOF shutdown, and reuse of existing ACL/reparse/single-link/durable-record operations. No SDK internals, supplier-private source, second agent loop, TCP port or UI change is introduced. Fixtures exercise the actual private record adapter rather than skipping Windows privacy evidence.

Type/build and helper syntax checks pass. New broad/ordinary stage and real source Windows Host/SDK qualification remain pending. All preceding local and helper counts below belong to the preceding implementation; they do not qualify this correction. Full accepted migration, assembled/physical/installed/platform/privacy gates remain binding. Preserve DSH, selected releases, canonical dirty main and explicit model/speech/GPU placement; the Harness goal remains active.


## October 11 owned Windows Pi command jobs qualification

Implementation **`cbcd5b397a7656a4d43bfc8a0e4e627bfb325afd`** replaces direct-process-only Windows shell Stop with the existing owned kernel Job. The [command adapter](WINDOWS-SHELL-JOBS.md) waits for a contained workload readiness marker before releasing approved CMD text. Ordinary detached descendants retain ownership after leader exit. Parent/job Stop, private lease EOF and supervisor crash terminate only that range. Encoded command output cannot forge control receipts; fragmented UTF-8 and independently bounded frames preserve output. Missing/malformed evidence or uncertain drain stays unknown without replay. Failed bootstrap has no direct shell fallback. The raw lease reader also avoids a daemon-held standard-stream lock during natural Python exit. No dependency/native binary, supplier-private source, new agent loop or approved UI/layout change is introduced.

Final prepared full source: **829 Node cases/823 passes/six explicit optional/platform skips**, zero failures/cancellations; **880 Python cases/838 passes/42 optional/platform skips**, zero failures. Final ordinary unselected stage **21**, bundled Node **24.19.0**, four workers and unchanged deadlines: **314 cases/310 passes/four explicit Windows skips across 60 files**. Its actual Host/SDK/Qt/Chromium cohort covers existing plans/goals/jobs/delegation/desktop, inspection, MCP, queues and reasoning; the new framing tests resolve the selected staged module. Every one of **339 compiled files** matches source. **19,088 production dependency files**, **709 license files**, Node/lock/distribution/native records match stage 20. Strict Debian inventory remains **126 npm instances/four native components**. The Python helper/owned worker source and selected public MIT DSH portions/notices match the recorded implementation and stage. No runtime overlay or installed selection changes.

Actual source Windows helper evidence: **eight cases pass on x64 and eight on ARM64**, including readiness/fast binary output, Unicode paths/environment/quoted metacharacters, forged printed receipts, nonzero exit, Stop/EOF/supervisor crash, leader-exit survival/natural drain/Stop, refused requests and failed Job bootstrap without target execution. Independent observers hold read-only kernel process handles. Complete [x64 desktop workflow](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38120880272/job/114415180621) and [ARM64 desktop workflow](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38120880272/job/114415180761) pass at this exact implementation. This does not substitute for actual Host/SDK or assembled Windows evidence. The matching [Windows qualification run](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38120880484) is queued behind the preceding live workflow; no job is manually restarted or cancelled. An independent `windows-command-jobs.yml` source Host/SDK gate now runs both Windows kernels without installer dependencies, while full assembled/installed qualification remains separate. Fresh published-head platform/package evidence remains required.

Retained preparation failure: the first broad Node run used system Python without QtTest (**829 cases/811 passes/twelve failures/six skips**); the failures show the missing native fixture prerequisite. The final prepared Qt run above passes with the same assertions/product deadlines. The initial implementation review also corrected pre-ready fast output, a repeated-cancel stream recursion, per-frame versus transport-chunk bounds and the daemon buffered-input shutdown risk before publication; no unobserved Windows result is claimed. Type/build/shader/design/version, authored whitespace and tracked/history private-source boundary checks pass. All local test/build/staging handles settle. Two exact-alias synthetic brokers had already exited; the remaining broker is authenticated-shut down after private state/key/socket, listening-inode and peer-PID checks. No alias process remains before its owned link/empty directory is removed.

The complete accepted migration remains active. Actual concurrent/live services and Browser/MCP/desktop workflows; Windows Host/assembled/physical acceptance and Unix crash-range scope; full provenance/global/legacy/attachment history and performance; embedded/live routing/resources/Hindsight and authoritative integration receipts; actual Resonant Voice/audio and wiki/search; Home/mobile/multiple windows; complete SDK/resource/effect failure boundaries; and all platform/package/installed/update/rollback/privacy gates remain required. Preserve canonical dirty main, historical/private work, selected releases, DSH and explicit model/speech/GPU placement. No merge, installed promotion or DSH retirement is authorized by this checkpoint.

## October 11 Pi desktop specialist jobs checkpoint

Implementation **`f3a3d4ac476f71c86ea0f2c9ffe3fcfb218cbb91`** consolidates the [desktop specialist](DESKTOP-SPECIALIST.md#shared-durable-jobs-lifecycle--october-11) with [durable Pi jobs](PI-JOBS.md#desktop-specialist-jobs). Awaited `desktop_delegate` and background operator/model starts use the same public SDK producer, frozen selected image model/effective thinking level, fixed tools and strict brief. The child has distinct saved native history, screenshots, tool pairs and provider observations. OS consent, evidence and independent Stop retain parent ownership. Both evidence intent and the job checkpoint precede input dispatch. Restricted approvals appear on the parent with child scope. Parent/job/child/direct desktop Stop reach the actual worker; unconfirmed release stays unknown even after cancellation. Restart never reconnects or replays. Known usage is attributed once through the existing confirmed native marker. Ordinary parent settlement now preserves a background child’s approval and consented desktop connection; direct desktop tools are fenced from admitted desktop jobs as well as running specialists.

The actual standalone Harness Jobs form accepts task/success criteria/constraints and bounded execution. Parent-owned child-native pages/hash-bound excerpts and optional provider observations/payload excerpts also work in the scoped cold read-only inspector. These reads do not infer, dispatch producers or add usage. The existing Native/Browser layout and explicit model/speech/GPU settings are preserved. Standalone direct specialist runs also save private native history; new child files are tightened to 0600 after public message events and settlement inside 0700 directories. Native history and optional provider captures have separate retention from the desktop evidence quota; no global storage or spending bound is claimed.

Final full-source Node: **820 cases/818 passes/two existing optional skips**, zero failures/cancellations. Final ordinary unselected stage **20**, bundled Node **24.19.0**: **212 passes across 47 files**, zero failures/skips, with **four test workers** and unchanged product/test deadlines. Actual Host/public SDK/desktop Python-client IPC exercises synthetic consent, fresh tokens, saved intent, success/refusal/disconnected input/failed Stop, request/tool/output/time bounds, scoped approvals, foreground/background settlement, direct/parent/individual Stop, crash recovery, cold originals and one-time usage. Actual Chromium qualifies the desktop form, literal HTML rendering, 640-pixel viewport, child original/payload inspection, Stop and scoped cold reads. The separate current public ESM SDK-root fixture passes 24 source and 14 staged specialist cases; the focused five staged MCP authorization cases pass. The independent desktop wire peer is not physical OS consent or live model perception. Native Python application/service source is unchanged from retained 872-case/835-pass/37-skip evidence; no new full Python run is claimed.

All **336 compiled files** match stage 20. All **19,088 production dependency files**, **709 license-inventory files**, Node/lock/distribution/native records match preceding stage 19. Strict Debian native inventory remains **126 npm instances/four native components**. Selected DSH ring source equals preceding published HEAD, and its compiled/staged bytes plus original MIT/source notices match the preceding qualified stage. No new dependency, native binary, supplier-private source, SDK patch/private entry or copied upstream module is introduced. Root authored-source licensing and existing selected MIT notices remain distinct. Build/type/shader/design/version, authored whitespace and tracked/history private-source boundary checks pass. All final build/test/staging handles settle. Two remaining exact-alias offscreen brokers are authenticated-shut down after private state/key/socket and process listening-inode verification; all alias processes are gone before removing only its owned directory link/empty directory. Earlier matching brokers had already exited.

Retained preparation/failure evidence: the synthetic model first assumed screenshot results ended with a plain tool message and used the wrong wire output-limit field; current assertions follow actual multimodal SDK messages and published provider fields. The native-file permission assertion found the SDK’s ambient 0664 mode; current specialist protection enforces 0600. A full crash assertion sampled native bytes before the dispatched action’s result had saved: **820 source cases/817 passes/one failure/two skips**. It now waits for the next actual provider request after that tool result, without changing product behavior or deadlines. A temporary staged SDK-root driver used CommonJS resolution for the import-only public package; it failed before specialist tests (**807 source cases/804 passes/one failure/two skips**, **199 staged cases/198 passes/one failure**). It now selects the package’s published ESM root and the staged compiled specialist. The default-parallel staged cohort then had **212 cases/211 passes/one failure**: existing MCP metadata sign-in evidence reached its 1000-ms request timeout during simultaneous full-source/staged work. The same five-case MCP file passed focused and the final 47-file stage passed with four test workers and unchanged timeouts. Contention is an inference; a sole production/root cause or product fix is not claimed. Final counts above supersede these scoped runs.

Preceding published **`7069d383e035ee322132634a70df2338d4a7be1a`** has **20 hosted successes and two verified running Windows native-runtime jobs** at observation: [x64 114407594082](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38117688497/job/114407594082), [ARM64 114407594116](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38117688497/job/114407594116). No hosted job is manually restarted or cancelled. Fresh matching-head hosted/package/platform acceptance remains required. The Mac synthetic fixture uses its own presence-only helper stub and private desktop peer; physical Mac Screen Recording/Accessibility/capture/input and installed acceptance remain separate. Windows desktop control is unavailable, and desktop-wire cases are explicitly skipped there.

This closes the specialist’s separate ephemeral lifecycle gap within the recorded source/staged scope. It does **not** close the combined P1 or full accepted migration. Actual concurrent Browser/MCP/desktop/live-provider workflows; Windows descendant-tree Stop; structured/live MCP health/OAuth/search/Playwright/Comfy/Blender/Unreal; complete provenance/global/legacy/attachment history and representative performance; embedded/live routing/resources/Hindsight and authoritative integration receipts; actual Resonant Voice/audio and wiki/search; Home/mobile/multiple windows; complete SDK/resource/effect failure boundaries; and all platform/package/physical installed/update/rollback/privacy gates remain required. Preserve canonical dirty main, historical/private work, selected releases, DSH and explicit model/speech/GPU placement. This checkpoint authorizes no merge, installed promotion or DSH retirement. The complete Harness goal remains active.



## October 11 Pi jobs and delegation checkpoint

Implementation **`26a6c07a28f618a6446f64c40cd9ddbca16cb825`** adds [durable background jobs and bounded child sessions](PI-JOBS.md) to the existing Pi Host. Exact parent scope, explicit root/nested grants, inherited model/reasoning/policy/resources, distinct native owners, scoped approvals, real command producers, request/tool/time/output limits, Stop and restart-unknown outcomes qualify in private synthetic fixtures. Model start/wait/read and the actual Harness Jobs UI pass. Armed goals wait for their jobs and wake through the original queue. Child usage is attributed once through public native usage, with saved-entry confirmation and stable marker reconciliation; read/wait never adds usage. Idle completion uses a public custom message with `triggerTurn:false`, and blank-parent persistence remains pending until ordinary chat saves it. Corrupt job evidence disables background admission while ordinary chat remains usable. Stop reaches the producer even if its receipt cannot be saved; uncertain settlement stays unknown. Trusted extension code and escaped process effects are not sandboxed or rolled back.

Final full-source checks: **809 Node cases/807 passes/two existing optional skips**, zero failures/cancellations. Final ordinary unselected stage **19**, bundled Node **24.19.0**: **187 passes across 45 files**, zero failures/skips. The 18 focused job/registry/Chromium cases pass, including real permitted writes and command processes, denied root/nested calls, parent/individual cancellation, grant/child approval routing, request/tool/output limits, actual crash recovery, one-time native usage and notification, blank-parent persistence, goal wake, damaged receipts and settlement/Stop write obstructions. The obstruction fixture replaces its own temporary job directory with a file; it is not a physical disk-failure qualification. Current Qt/Browser cases are in the Node cohorts. Native Python source remains unchanged from retained 872-case/835-pass/37-skip evidence; no new full Python run is claimed.

All **336 compiled files** match stage 19. All **19,088 production dependency files**, **709 license-inventory files**, lock/distribution/native records and Node/esbuild/Photon/QuickJS bytes match preceding stage 18. Inventory remains **126 npm instances/four native components**; no overlay or installed promotion. Public DSH MIT ring is pinned to `d743267388641bc76f17c45ce8b4c231aed1d32c`; original SHA-256 **`ce5c351de29390a08cd459bf9b71194a1da6bcfceb6bbdf06ae4b8367528efc9`** and unchanged original methods are checked. Only the type import and explicit snapshot restore method change. Its full original license/source notice matches compiled/staged bytes; no supplier-private source or new npm/native dependency is introduced. Adjacent retained chunks are coalesced and metadata is independently bounded. Build/type/shader/design/version, authored whitespace and tracked/history public-source checks pass. Final owned handles settle; four exact-alias offscreen brokers are authenticated-shut down after private state and listening-inode verification, then the unused Qt alias is removed.

Retained earlier failures: the first child middleware lookup refused creating a new parent; it now checks only existing child metadata. A custom notification incorrectly used `nextTurn` and therefore was absent from saved idle native history; the public idle append plus saved confirmation fixes it. Initial settlement-write fault tests returned `completed` after persistence failed because the generic catch skipped terminal state; the current implementation reports unknown and preserves Stop despite write loss. Earlier source **808 cases/805 passes/two skips/one failure** and staged **186 cases/185 passes/one failure** belong to that pre-fix boundary. Final counts above supersede those scopes; no deadline, model setting or production failure is hidden by a fixture change.

Previous published head **`712094a579a9af4868e72a7a67b2066701caeede`** has **18 hosted successes/two skips/one failure/one running Windows ARM64 job** at observation. [Debian failure](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38115674086/job/114400176488) timed out waiting for prompt-editor delete cancellation. That actual Chromium fixture passes focused and full local/staged runs; its hosted trigger/root cause is unproved. [Windows ARM64 runtime](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38115674085/job/114400221825) remained running; no hosted job is manually restarted or cancelled. Fresh exact-head hosted/platform/package evidence remains required.

This advances the complete accepted migration rather than replacing it with a registry-only or read-only delegation subset. Desktop-specialist durable jobs/usage consolidation, actual concurrent Browser/MCP/desktop and live provider workflows, Windows descendant-tree Stop, Mac/platform/installed qualification and every remaining P0/P1 gate remain required. Preserve canonical dirty main, historical/private work, selected releases, DSH and explicit models/speech/GPU placement. This checkpoint authorizes no merge, installed promotion or DSH retirement.

## October 11 Pi persistent goals and continuation checkpoint

Tested implementation source: **`f98ac9973e84d60fe48b52babbc52cd6132d0b55`**, qualified **11 October 2026**. The following qualification commit changes documentation only. [Persistent Pi goals](PI-GOALS.md) add exact revisioned active/paused/blocked/complete state, edit/clear tombstones, normalized blockers and strict native ancestry replay. A selected public DSH MIT fold retains its exact decoder/transition body; only imports and attribution change. The original source SHA and complete DeepSeek MIT notice accompany compiled/staged source. No DSH service/driver/loop, supplier-private source, SDK patch/private import, new npm/native dependency or second conversation loop is introduced. Root authored-source licensing and selected upstream MIT licensing remain separate.

Model get_goal/create_goal/update_goal follow existing read/change permissions; model creation/resume remains disarmed. Explicit authenticated human start/resume arms sequential continuation through the existing public Pi AgentSession and durable Host queue. Ordinary waiting inputs retain priority. Only actual SDK-admitted goal user inputs advance the positive round-count limit (default 256); it is not a token, spending or wall-clock budget. Goal state/activation grants no new authority and completion is the caller's report, not independent outcome verification. Stop pauses active loaded state and disarms/cancels the actual owner; waiting automatic reservations are removed on Stop/restart. Provider failure and handled input stop continuation. Unknown active receipts require explicit inspection/acknowledgment before a new resumed round, with no replay. Restart/fork/resource reload/shutdown disarm. Settled improvement/steering, MCP management and reload boundaries wake still-armed idle owners without re-arming disarmed ones; the actual slow improvement/cancellation fixture qualifies its barrier and wake.

Goal snapshots and admissions use native augmentor/goal-change-v1 and augmentor/goal-round-v1 custom entries. Each admission binds its unique queue ID, exact goal reference/round and SHA-256 of the public admitted user role/content/timestamp. Strict replay rejects earlier corruption, reused IDs, revision/round gaps, missing or mismatched user originals and partial tails without latest-snapshot fallback. A process-local known live admission stays inspectable while a public SDK message-end extension awaits persistence. Inspection preserves activation; operator Pause disarms immediately and appends one pause after actual user settlement. Cold reads never accept that process-local exception. Public append acknowledgment, the SDK's deferred blank-session saving, saved inspection and external outcome verification remain distinct.

Cold session.goal uses verified NativeHistory custom/associated-user originals and other identity metadata without opening/migrating an SDK owner, resource/MCP startup, inference or action replay. The complete selected ancestry is bounded to 4096 entries, 4 MiB of custom entries, a separate 4 MiB of associated-user originals and 256 KiB per decoded record; unavailable coverage preserves originals. Initial index construction/verification retains its separately reported I/O, not a representative performance qualification. Actual SDK forks inherit earlier admitted counts and start disarmed. Editing a goal-sourced input excludes its matching admission before accepting the replacement ordinary input; parent bytes remain unchanged. The standalone Harness Goal tab adds safe text, phase/activation/rounds and operator controls with stale draft/reference preservation. Scoped read-only inspection denies writes/other conversations. Actual Chromium covers controls and a 640-pixel viewport. Approved Native/Browser layout and owner model/speech/GPU choices remain unchanged; common Node/web semantics serve Linux/macOS, with installed/physical acceptance separate.

Final full source Node: **791 cases/789 passes/two existing optional skips**, zero failures/cancellations. Stable ordinary unselected Node **24.19.0** stage 18: **169 passes**, zero failures/skips, across **42** SDK/private IPC/MCP/offscreen Qt/loaded Browser/Harness/ws files. All owned final build/test/staging handles exit normally. Python application/service/test source is unchanged from retained **eb6ecc85b63074233cf8a789f26d2a892a76fec4** full qualification, **872 cases/835 passes/37 existing skips**; no new full Python run is claimed. Current actual Qt/Browser checks are included in the Node cohorts. These are independently authored synthetic providers/resources/accounts, not live-provider/service, physical or installed acceptance.

Build/type/shader/design/version, whitespace and tracked/history public-source checks pass. All **325 compiled files** match stage 18. All **19,088 production dependency files**, **709 license-inventory files**, locks/generated distribution/native records and Node/esbuild/Photon/QuickJS hashes match preceding ordinary stage 17. Strict Debian native scanning retains **126 npm instances/four native components**. The newly selected MIT notice in compiled runtime/vendor/dsh-goal matches pinned public source and vendored source byte for byte, SHA-256 **ebb4f09972aee8608be255debaf78451a68e95c290f55c240dec2ecfa16ea6be**. No overlay or installed selection is used. Two remaining exact-alias offscreen synthetic dictation brokers receive authenticated shutdown after exact arguments, private temporary state/key/socket and listening process socket-inode verification. All alias processes are verified gone before removing only the owned directory link/empty alias. Canonical dirty main, historical/private work and owner-selected releases remain untouched.

Retained preparation/failure evidence: the first Goal GUI run had **five cases/four passes/one failure** because its new JavaScript module lacked an explicit static asset route; the route is registered. The first improvement-barrier cohort had **11 cases/ten passes/one failure** because its fixture expected one model request per goal input. The actual SDK uses two requests around a read tool; assertions now verify those actual roles plus one improvement request and one admitted goal input, without changing product limits/retry policy. Before the goal-edit fix, the strengthened actual SDK case failed against ordinary stage 18 with an unavailable child projection because it inherited an orphan round receipt. The final branch boundary removes that receipt and the current source/staged case passes. The first staged cohort used a relative test-root path: **169 cases/168 passes/one failure**, Browser runtime MODULE_NOT_FOUND under its temporary work directory. Using the required absolute test-root path corrects that preparation; the same final 42-file staged cohort passes with unchanged product bytes. Earlier passing source runs are retained as earlier scoped evidence, not substituted for the final-source run.

Preceding published **13c4d82840e9bfafd60f72da1d3f7c8e4a11b733** has **20 hosted successes and two verified running Windows runtime jobs** at observation: [x64 114395803456](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38113590027/job/114395803456), [ARM64 114395803521](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38113590027/job/114395803521). No hosted job is manually restarted/cancelled. Fresh matching-head hosted/platform/package evidence remains required; prior-head success does not qualify this head.

Next: general background jobs and delegation with parent/child authority, limits, Stop, durable outcomes and one-time usage accounting. This goal/continuation slice does not close their combined P1 gate or the full goal. Every accepted P0/P1 requirement remains binding: complete provenance/global/legacy/attachment history/performance; embedded/live routing/resources/Hindsight and authoritative integration receipts; actual Resonant Voice/audio; wiki/search; structured/live MCP health, representative live OAuth/refresh/search/Playwright/Comfy/Blender/Unreal and arbitrary stream/drop failures; Home/mobile/multiple windows; complete platform/package/physical installed/update/rollback/privacy acceptance. One qualified loader recovery does not establish all SDK/resource failure boundaries or opaque side effects. Preserve DSH, historical/private work, selected releases and approved Native/Browser UI/model/speech/GPU choices. Do not merge/promote/select an owner release, retire DSH or complete the full goal from this checkpoint. Earlier dated records retain historical scope.


## October 11 Pi plans and todos checkpoint

Tested implementation source: **`325029c435d87f082da6ee01bf376b9908ff8f03`**, qualified **11 October 2026**. The following qualification commit changes documentation only. [Branch-owned plans and todos](PI-PLANNING.md) add public SDK **plan_read**/**plan_update**, private **session.plan** and a read-only Harness Plan view. Full snapshots live in native **augmentor/plan-v1** custom entries with fresh UUID revisions, stable step IDs, explicit states and bounded content. Every tool call reconstructs the latest selected ancestry; there is no authoritative closure cache or separate planning database. Updates refuse stale revisions and invalid input before append. Plan state reports progress, grants no authority and does not prove completion. Stop retains the last reported step states. Read-only Native/Browser policy refuses updates; restricted presets retain their existing approval path. Native/Browser layout is unchanged; their existing inspector reaches this standalone Harness view.

Public extension append acknowledgment remains distinct from disk persistence, including the SDK's deferred blank-session save. Cold inspection uses the verified NativeHistory index without opening/migrating an SDK manager, loading resources, probing MCP, inference or tool replay. Projection ancestry/custom-byte/record bounds report coverage gaps; initial index construction and enclosing-block verification retain their separate existing I/O limits. An invalid newest matching record is not replaced by an older valid one. Originating native session/tool call and current child identity remain separate. Branch inheritance excludes later abandoned futures and child updates preserve every parent byte. Safe text rendering, stale selection results, scoped read-only reads, reload and a 640-pixel viewport qualify through actual Chromium. Reported completion, provider reply, native append and independently verified external outcome remain distinct.

Final full source Node: **780 cases/778 passes/two existing optional skips**, zero failures/cancellations. Stable ordinary unselected bundled Node **24.19.0** stage 17: **158 passes**, zero failures/skips, across 38 SDK/private IPC/MCP/offscreen Qt/loaded Browser/Harness/ws files. The subsequent change is test-only Browser branch readiness; its current ordinary-stage case also passes, with no product byte changed. Focused actual SDK/native-original/Chromium/Context cohort: **six passes**. Native Python application/service/test source remains unchanged from the retained **eb6ecc85b63074233cf8a789f26d2a892a76fec4** full qualification, **872 cases/835 passes/37 existing skips**; no new full Python run is claimed. Current actual Qt/Browser checks are included in the Node cohorts. All final owned test/build/staging handles exit normally.

Build/type/shader/design/version, whitespace and tracked/history public-source checks pass. All **314 compiled files** match stage 17. All **19,088 production dependency files**, **709 license files**, locks/generated distribution/native records and Node/esbuild/Photon/QuickJS hashes match preceding ordinary stage 16. Strict Debian native scanning retains **126 npm instances/four native components**, no overlay or installed selection. Official Pi 1.1.0 MIT todo/plan-mode examples were inspected for their public branch-state pattern; terminal widgets, tool activation changes and text-marker completion are not copied. Independently authored product/fixtures add no supplier/private source, SDK-private import/patch, dependency, native component, changed MIT notice or second loop. Common Node/web behavior serves Linux/macOS without new Python/OS adapters; physical and installed acceptance remains separate.

Retained preparation/failure evidence: the initial owner fixture expected a pre-dispatch execution status even though the actual SDK reports a dispatched-tool error conservatively as unknown; the assertion now checks that actual guard and unchanged plan records. Chromium readiness initially read DevToolsActivePort before creation. The new UI fixture clicked the old document immediately after reload, then failed to replace a same-origin hash document and to enable its Page-domain startup script. It now verifies document/fragment identity, loads a fresh inspector document and explicitly holds the initial subscription. That actual held request proves the Read-only label precedes completed selection. Context fixtures now wait for completed selection and initial Trajectory before clicking another view. Original assertions, deadlines and single-dispatch/no-replay requirements are unchanged.

The first broad run used an incorrectly constructed interpreter-only alias, losing the Qt virtual environment: **765 cases/715 passes/46 failures/two cancellations/two skips**. The corrected directory alias imports the actual Qt environment. Its first broad run had **780 cases/777 passes/one Browser branch-selection failure/two skips**; that case passed in the stable staged cohort. The exact failing schedule is unproved. Its fixture now waits for the enabled first branch button and settled controls before its one click. Final full source and current staged Browser checks pass. Four exact-alias offscreen dictation brokers receive authenticated shutdown only after exact arguments, private temporary state/key/socket and process socket-inode verification. All alias processes are verified gone before removing both owned alias links/directories. Canonical dirty main, historical/private work and owner-selected model/speech/GPU/release state remain untouched.

Preceding published **804baee4495dd0073ba79d05e73b0c15bacc5024** has **18 hosted successes, one failure, two skips and one verified in-progress Windows ARM64 runtime job** at observation: [114389292157](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38111865770/job/114389292157). Its [Debian job 114389142285](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38111865736/job/114389142285) failed at the Context Read recorded source entry pointer check with a zero-size hidden control. The controlled startup case demonstrates one relevant race; the old exact schedule/sole cause remains unproved. New fixture readiness does not retroactively qualify that job. No hosted job is manually restarted/cancelled; fresh matching-head hosted/platform/package evidence remains required.

Next: full persistent goals, background jobs and general delegation with parent/child authority, limits, Stop, durable outcomes and one-time usage accounting. This planning slice does not close their combined P1 gate or the full goal. Every accepted P0/P1 requirement remains binding: complete provenance/global/legacy/attachment history/performance; embedded/live routing/resources/Hindsight and authoritative integration receipts; actual Resonant Voice/audio; wiki/search; structured/live MCP health, representative live OAuth/refresh/search/Playwright/Comfy/Blender/Unreal and arbitrary stream/drop failures; Home/mobile/multiple windows; complete platform/package/physical installed/update/rollback/privacy acceptance. One qualified loader recovery does not establish all SDK/resource failure boundaries or opaque side effects. Preserve DSH, historical/private work, selected releases and approved Native/Browser UI/model/speech/GPU choices. Do not merge/promote/select an owner release, retire DSH or complete the full goal from this checkpoint. Earlier dated records retain historical scope.


## October 11 pending MCP reload recovery checkpoint

Tested implementation source: **`3e278de5f7fad42fed95715aed667d166a146f60`**, qualified **11 October 2026**. The following qualification commit changes documentation only. [Pending MCP reload recovery](MCP-TRANSPORT.md#pending-mcp-reload-recovery) qualifies a public loader rejection after the old extension API is invalidated and before a replacement runner exists. A bounded snapshot of observed external namespace names permits explicit revision-checked repair while preserving the same Pi owner, native identity/history, selected model and paused queue. Live catalogs refresh the snapshot; unavailable/unloaded owners without a pending reload and observed snapshot cannot use it. The 256-name limit refuses excessive catalogs without truncation. Snapshot evidence grants no tools and claims no live health. Product code uses only the existing public Pi 1.1.0 lifecycle/registration APIs and Host queue; no supplier/private source, SDK patch/private import, dependency/native component, copied notice or second loop is introduced.

Direct/queued prompt admission and queue continuation now refuse pending configuration before changing waiting receipts or pause state. Known duplicate receipts, cancellation and inspection remain available; active-management error priority is preserved. A refreshed approved factory can register a conflicting name after preflight. Reload completion therefore requires no managed registration errors and ownership of every configured server. Failed registrations stay **profile-saved-partial** with pending flags. Explicitly removing the conflicting managed name can settle a later reload; editing a resource file alone is not claimed to remove its loaded external registration.

Final product-code full source Node: **775 cases/773 passes/two existing optional skips**. Stable ordinary unselected bundled Node **24.19.0** stage 16: **153 passes**, no failures/skips, across 35 SDK/private IPC/MCP/offscreen Qt/loaded Browser/Harness/ws files. The only subsequent test change makes the isolated preload argument a portable file URL; all **three current source and three current bundled-stage recovery cases** pass, with no product byte changed. Native Python application/service/test source remains unchanged from the preceding qualification at **eb6ecc85b63074233cf8a789f26d2a892a76fec4**, whose full run had **872 cases/835 passes/37 existing skips**, zero failures; that is retained baseline evidence, not a new Python run. Current actual Qt/Browser RPC/control cases are included in the source/staged runs. All owned test/build/staging handles exit normally.

Actual public-SDK/private-owner/provider/account fixtures establish the pre-runner rejection before replacement startup, generic partial receipts without raw fault text, unchanged parent bytes/native identity/model/paused queue and no configuration inference/tool replay. Both loaded Native owners settle after explicit repair. A separate read then produces exactly one original plus one observation/reasoning hook per actual request, with the same native identity. Retained/current namespace conflicts are refused; a public-loader case proves the external-name limit and unloaded-owner refusal. The late-conflict fixture checks the actual disabled external registration and managed error count before judging its receipt. Pending direct/queue/resume refusals preserve an exact queue snapshot. Existing nested mutation, startup admission, Browser work exclusion, cancellation and real shared-client memory reload cases also pass. These are synthetic services/resources/accounts, not live Hindsight/OAuth/service or physical acceptance. Common Node behavior serves Linux/macOS without Python/OS-adapter/layout changes.

Build/type/shader/design/version, whitespace and tracked/history public-source checks pass. All **311 compiled files** match ordinary stage 16. All **19,088 production dependency files**, **709 license files**, locks/generated distribution/native records and Node/esbuild/Photon/QuickJS hashes match preceding ordinary stage 15. Strict Debian native scanning retains **126 npm instances/four native components**, with no overlay or installed selection. Two remaining exact-alias dictation brokers receive authenticated shutdown after exact source/server arguments, offscreen environment, private temporary state/key/socket and process socket-inode verification. All alias processes are verified gone before removing only the owned interpreter link/directory. Canonical dirty main and owner-installed/model/speech/GPU state remain untouched.

Retained baselines: the corrected pre-runner owner fixture failed explicit repair with **configuration-not-saved** before the snapshot fix. Against ordinary stage 15, the strengthened existing options cohort had **four cases/three passes/one failure** because a refused prompt created a **Not sent** waiting receipt. The observed late-conflict stage-15 case had **one failure** because it reported **session-options-applied** despite the verified managed registration error. Initial fixture preparation moved the operator watch to a second conversation; it now restores the tested owner's watch. The first focused run after admission changes had **11 cases/10 passes/one failure** because active management returned the new pending message ahead of the established management message; product priority is restored. Initial late-conflict attempts rewrote a module without independently establishing refreshed registration and are not defect baselines. The corrected factory reads its own marker and verifies actual conflict evidence. Corrected focused **12 cases** and final broad/stable runs pass. No authority, deadline, settlement assertion or no-replay requirement is relaxed. The earlier pre-registration-guard broad runs remain scoped intermediate evidence.

Preceding published **`bd488a928be716550c092eccda963a4565350e88`** has **16 registered hosted successes and one verified in-progress installed-package job** at observation: [114387277896](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38110606646/job/114387277896). Its Windows desktop, macOS feasibility and Application SDK workflows are complete/successful; [Windows qualification run 38110606644](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38110606644) remains pending and has no registered runtime jobs in that snapshot. No hosted job is manually restarted/cancelled. Fresh matching-head hosted/platform/package evidence remains required.

Next: structured/live MCP health; representative live OAuth/refresh/search/Playwright/Comfy/Blender/Unreal; arbitrary stream/drop failures and provenance outside the observed managed boundary. This qualifies one public pre-runner rejection and does not establish recovery at every SDK/resource boundary or opaque resource side effects. Every accepted P0/P1 requirement remains binding: full provenance/global/legacy/attachment history and performance; embedded/live routing/resources/Hindsight; authoritative integration receipts; actual Resonant Voice/audio; wiki/search; plans/jobs/delegation; Home/mobile/multiple windows; complete platform/package/physical installed/update/rollback/privacy acceptance. Preserve DSH, historical/private work, canonical dirty main, selected releases and approved UI/model/speech/GPU choices. Do not merge/promote/select a release, retire DSH or complete the full goal from this checkpoint. Earlier dated checkpoints retain historical scope.

## October 11 exact MCP call linkage and coherent catalog checkpoint

Tested implementation source: **`eb6ecc85b63074233cf8a789f26d2a892a76fec4`**, qualified **11 October 2026**. The following qualification commit changes documentation only. [Managed call linkage](MCP-TRANSPORT.md#exact-managed-tool-call-linkage) composes public Pi 1.1.0 tool registration/execute, tool-call/result events, session identity/leaf reads and transport methods/listeners. Each actual invocation has an immutable operation ID; SDK call, transport request, connection instance, Host submission/turn and Augmentor model-request observation remain distinct domains. An observed parent is retained explicitly; unavailable boundaries are not inferred from ID text, arguments or timing. Native root/nested pre-hook originals and failed HTTP originals retain the same optional validated link. No supplier/private source, SDK-private import/patch, dependency, native component, selected MIT notice or second agent loop is added or changed.

Async-local scope isolates concurrent nested calls. Delayed SSE replies use the pending request's captured identity after execute ends; metadata/background requests receive no borrowed tool identity. Reused call IDs across later turns have separate operation IDs. Overlapping/unsettled result IDs cannot attach a stale native identity. Preparation, active/result association and public transport tracking are bounded at 256; duplicate pending transport IDs become a reported collision gap until closure. Historical unlinked originals remain readable without guessed backfill. Saved links survive optional diagnostic clearing, exact branch inheritance and cold reads; inherited originals keep their originating identity.

[Coherent operator snapshots](MCP-TRANSPORT.md#coherent-operator-catalog-snapshots) add optional **includeCatalog: true** to private **session.mcpActionStatus**. One synchronous handler samples the bounded catalog with its receipt without loading/probing/inference. Native and Harness consume it instead of displaying an earlier pending catalog beside a completed receipt. The actual Qt fixture holds a public reload, captures a real pending catalog, releases shutdown and returns that earlier response after completion. The prior ordinary stage 14 fails at profile settlement with **Stale pre-reload catalog is still displayed after completed receipt**; the current production client passes. This controlled baseline establishes the consistency defect, while the earlier broad failure's exact schedule remains unproved. Existing deadlines, controls and layout remain unchanged. Common Node/public SDK/Python Qt behavior serves Linux/macOS without adapter changes; physical OS/installed acceptance remains separate.

Final source Node: **772 cases/770 passes/two existing optional skips**. Ordinary unselected bundled Node **24.19.0** stage 15: **150 passes**, no failures/skips, across 34 SDK/private IPC/MCP/offscreen Qt/loaded Browser/Harness/ws files. Native Python: **872 cases/835 passes/37 existing skips**, zero failures. All final process handles exit normally. Actual private-owner and public SDK/wire fixtures qualify root/nested failure links, independent canonical call/wire IDs, delayed sibling receipts, exact Host/model observation joins and reuse across public option reload. The reused-ID owner branches at a committed reply, preserves every parent byte, refuses an abandoned future, clears diagnostics and cold-restarts without inference, new MCP probes or tool replay. Native remains sequential; only isolated SDK fixtures request parallel execution. These are independently authored synthetic provider/account/service cases, not representative live acceptance.

Build/type/shader/design/version, authored whitespace and tracked/history public-source checks pass. All **311 compiled files** match ordinary stage 15. All **19,088 production dependency files**, **709 license files**, locks/generated distribution/native records and Node/esbuild/Photon/QuickJS hashes match preceding ordinary stage 14. Normal staging and strict Debian native scanning retain **126 npm instances/four native components**, with no overlay or installed selection. The final stable stage run follows completed assembly; an earlier 150-pass run overlapped a repeat copy and is not used as the stable-artifact qualification. One remaining exact-alias test dictation broker receives authenticated shutdown after exact arguments, offscreen environment, owner-only temporary state/key/socket and process socket-inode verification. Transient shared-service children settle independently. All alias processes are verified gone before removing only the owned interpreter link/directory. Canonical dirty main and owner-installed/model/speech/GPU state remain untouched.

Retained fixture history: initial cases assumed an assistant rather than the actual custom branch leaf, used the unsupported **session.nativeInfo** method, selected streamed/tool-proposal history rather than a committed reply, and expected different branch-refusal wording. The product correctly refused that branch; fixtures now inspect the actual public/product contract. The first broad run had **772 cases/768 passes/two failures/two skips**: the new owner chose the unfinished tool proposal, and Native failed at profile settlement despite its completed receipt. A fixture edit overlapped that historical run; it is not final qualification. The controlled old-client baseline fails as expected, corrected focused cases and the final stable full-source/Python/stage runs pass. No deadline, authority, mutation/settlement assertion or no-replay requirement is relaxed.

Preceding published **`26b75d86e8e47548fad9daa3be1ea84fec58fd3c`** has **20 hosted successes and two verified in-progress Windows runtime jobs** at observation: [x64 114381973713](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38108949827/job/114381973713) and [ARM64 114381973649](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38108949827/job/114381973649). No hosted job is manually restarted/cancelled. Fresh matching-head hosted/platform/package checks remain required.

Next: complete structured/live MCP health, representative live OAuth/refresh/search/Playwright/Comfy/Blender/Unreal, arbitrary stream/drop failures and provenance outside this observed managed boundary. Catastrophic resource-loader failure before constructing a new public runner is not qualified by callback-error repair. Every accepted P0/P1 requirement stays binding: full provenance/global/legacy/attachment history and performance; embedded/live routing/resources/Hindsight; authoritative integration receipts; actual Resonant Voice/audio; wiki/search; plans/jobs/delegation; Home/mobile/multiple windows; and complete platform/package/physical installed/update/rollback/privacy acceptance. Preserve DSH, historical/private work, canonical dirty main, selected releases and approved UI/model/speech/GPU choices. Do not merge/promote/select a release, retire DSH or complete the full goal from this checkpoint. Earlier dated checkpoints retain historical scope.

## October 11 existing-session MCP option checkpoint

Tested implementation source: **`bd43ebe419631a22f8d61986ad73e44ba5d0bb08`**, qualified **11 October 2026**. The following qualification commit changes documentation only. [The owning lifecycle](MCP-TRANSPORT.md#existing-session-mcp-options) applies log retention and automatic codemode options to already loaded Native owners through public Pi 1.1.0 `AgentSession.reload({beforeSessionStart})`. The same AgentSession, manager/history, selection, policy and paused Host queue remain. Option application refreshes approved extensions/resources and rebinds execution, steering, reasoning and inspection before startup. The real shared memory client stops/flushes on reload and remains usable for renewed foreground leases; final shutdown still closes it. Factory reconstruction captures the new logging/discovery options and removes only observed managed codemode activation when disabled, preserving explicit activation.

Because public reload resets shared provider registrations, every surface must have idle turns/paused waiting prompts and no draft improvement before writing changed options. A global barrier excludes owner creation, provider/model/branch changes and prompt/queue dispatch, while permitting cancellation/inspection. Host-owned public input/tool guards refuse a startup/reload prompt outside an admitted turn. Once saved, Cancel waits for actual settlement; partial failure blocks that owner's prompts until an explicit repaired configuration settles. **session-options-applied**, safe **reloadedSessions** counts and **pendingSessionOptions: false** establish lifecycle application separately from connection/credential health. Registration-only changes retain their existing public event path. No second agent loop, supplier/private source/import/patch, dependency/native component or selected notice is added or changed.

Final source Node: **766 cases/764 passes/two existing optional skips**. Ordinary unselected bundled Node **24.19.0** stage 14: **144 passes**, no failures/skips, across the actual SDK/private IPC/MCP/offscreen Qt/loaded Browser/Harness/ws cohort including the new option/memory fixtures. Native Python: **872 cases/835 passes/37 existing skips**, zero failures; its application source is unchanged after that run, and the later Native fixture diagnostics plus latest Node admission guard qualify in the final source/staged Qt runs. All final process handles exit normally.

Actual authored stdio/private-owner cases prove logs start and stop growing after an explicit reconnect, both loaded owners apply discovery, native originals remain byte-for-byte prefix-identical, selected model and original owner remain, one nested-original/Context/reasoning hook runs per actual provider request, and a misleading read hint cannot bypass the reloaded mutation guard. Held public shutdown verifies saved-option cancellation, paused-queue preservation and Browser mutation exclusion. An actual held Browser provider request rejects option application before a profile write or Native wire change. A public startup callback fault produces a partial generic receipt; explicit retry repairs it without inference/replay. An authored reload input attempt creates zero provider requests, tool calls, user history or queue admissions. A separate public SDK/real memory client with a synthetic RPC sink verifies the same capture chunk/bind and an actual renewed two-second foreground heartbeat. This is not live Hindsight/account/service or physical installed acceptance.

Build/type/shader/design/version, authored whitespace and tracked/history public-source checks pass. All **308 compiled files** match ordinary stage 14. All **19,088 production dependency files**, **709 license files**, locks/generated distribution/native records and Node/esbuild/Photon/QuickJS hashes match ordinary stage 13. Normal production staging and strict Debian native scanning retain **126 npm instances/four native components**, with no overlay or installed selection. Four remaining exact-alias test brokers receive authenticated shutdown after exact server arguments, offscreen environment, owner-only temporary state/key/socket and process socket-inode verification. All alias processes are confirmed gone before removing the verified owned interpreter alias. Transient shared-service children settle without broader process termination. Canonical dirty main and owner-installed/model/speech/GPU state remain untouched.

Retained failure history: early type checking needed explicit model availability/observation binding; initial owner fixtures incorrectly assumed an unpaused queue was paused, memory expected an unsuffixed rather than actual chunked capture ID, and a second watch replaced the first conversation's subscription. Fixtures now explicitly pause, compare the exact original chunk and own separate Browser/Native watches. The first wider source run had **765 cases/761 passes/two failures/two skips**: Chromium prepared a hit but actual events missed the Improve target, and Native reported an empty AssertionError. The recovered three-case UI run passed; Native now records its phase/type/bounded receipt metadata, with no claimed sole cause. Prompt preparation uses the existing render-aware pointer helper, reobserves after two animation frames and dispatches exactly one click. Original deadlines, mutation assertions and product layout are unchanged. The latest admission test, final full source and ordinary stage pass; prior failures are not retroactively qualified.

Preceding published **`67c5d7ce74b3ae25b0e7e0799a0fb5d5634f09a6`** has **18 hosted successes, one failure, two skips and one verified in-progress Windows ARM64 job** at observation: [114375454800](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38107177355/job/114375454800). Its [Debian job](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38107177337/job/114375271731) failed at Codex memory-companion startup and the Harness Undo pointer. The pointer log proves pointer-down reached Improve while pointer-up reached the body after viewport changes. The companion log lacks child diagnostics, so startup's exact cause remains unproved. The fixture now records bounded child stderr/exit state and early exit within its unchanged 100×20 ms budget. No hosted job is manually restarted/cancelled; fresh matching-head hosted/platform/package checks remain required.

Next: complete structured/live MCP health, representative live OAuth/refresh/search/Playwright/Comfy/Blender/Unreal, arbitrary stream/drop failures and canonical causal IDs. Catastrophic resource-loader failure before constructing a new public runner is not qualified by the tested callback-error recovery. Every accepted P0/P1 requirement stays binding: full provenance/global/legacy/attachment history and performance; embedded/live routing/resources/Hindsight; authoritative integration receipts; actual Resonant Voice/audio; wiki/search; plans/jobs/delegation; Home/mobile/multiple windows; and complete platform/package/physical installed/update/rollback/privacy acceptance. Shared Node/public-SDK/common Qt behavior serves Linux/macOS without adapter changes; physical platform evidence remains separate. Preserve DSH, historical/private work, canonical dirty main, selected releases and approved UI/model/speech/GPU choices. Do not merge/promote/select a release, retire DSH or complete the full goal from this checkpoint. Earlier dated checkpoints retain historical scope.

## October 11 observed MCP connection checkpoint

Tested implementation source: **`7f3b3c9a4f1cf198ff13348667034b049de07077`**, qualified **11 October 2026**. The following qualification commit changes documentation only. [The connection contract](MCP-TRANSPORT.md#observed-connection-lifecycle) records safe public HTTP/stdio lifecycle metadata in native `augmentor-mcp-connection/1` entries, separate from optional diagnostics and model context. Loaded catalog/UI evidence distinguishes current and selected-branch saved generations, negotiation observations, sticky closure, last problems and unsaved append gaps. Reconnect epochs prevent old closure from replacing the current instance. Tracking limits are explicit: 256 pending metadata IDs, 256 loaded server summaries and the existing 64-server/256-tool catalog. Cold reads do not load/connect/probe; native append acceptance follows the SDK's deferred blank-session persistence policy. This is observed lifecycle evidence, not full structured SDK/service/credential health.

[Token-provider qualification](MCP-TRANSPORT.md#token-provider-failure-before-an-http-attempt) independently establishes that generic tool errors already retain sibling receipts but expose callback text, typed tool sign-in errors make the built-in extension drop an admitted sibling receipt, and standalone background GET errors only report an error while retaining pending work. The guard sanitizes messages, correlates token failure through public send's asynchronous context, drains admitted work before typed failure, refuses new tools and preserves cancellation/timeout/close. A background GET gets no fictitious request/dispatch identity; its managed typed policy closes only after drain. Test-only SDK parallel execution remains distinct from unchanged sequential Native behavior. Failed mutation calls produce zero wire POSTs/retries. No new agent loop, supplier/private source/import/patch, dependency, native component, selected notice, model/permission change or UI layout change is introduced.

Final source Node: **760 cases/758 passes/two existing optional skips**; ordinary unselected bundled Node **24.19.0** stage: **138 passes**, no skips; Native Python: **872 cases/835 passes/37 existing skips**. All final handles exit normally with zero failures. Actual public SDK/codemode and HTTP/client fixtures qualify tool versus GET baselines and control failures. Actual private owner verifies no inspection inference/probe, reconnect, one separate explicit tool read, safe native persistence/disabled cold restoration and explicit append-fault gaps. Production Qt and Chromium assert the connection/negotiation cue in existing evidence paragraphs. The Node runtime and common Python dialog serve Linux/macOS without adapter changes; physical OS/installed use and live accounts/services remain unqualified.

Build/type/shader/design/version, whitespace and tracked/history public-source checks pass. All **308 compiled files** match ordinary stage 13. All **19,088 production dependency files**, **709 license files**, locks/generated distribution/native records and Node/esbuild/Photon/QuickJS hashes match preceding ordinary stage 12; normal staging and strict Debian native scanning retain **126 npm instances/four native components**, with no overlay. Six test brokers were observed under the fresh interpreter alias; four remained when cleanup began and received authenticated shutdown after exact command, offscreen environment and owner-only temporary socket/state verification. This includes inherited-HOME processes whose actual sockets were confirmed in offscreen temporary state. All alias matches are verified gone, then the owned alias is removed. No owner-installed release/speech/model/GPU setting is selected or changed.

Retained failures/corrections: early token fixtures failed before catalog readiness, incorrectly assumed generic errors lose siblings, and serialized rejected Error values as empty objects. Preparation now waits for the actual read registration and reports rejected reasons explicitly. An earlier held background GET baseline expected closure but timed out; public-client inspection confirmed report-only behavior. Corrected generic/typed GET baselines release and verify the exact original receipt without changing deadlines. The first full source run had **760 cases/753 passes/five failures/two skips**: older auth restoration cases required whole-file equality even while explicitly rebinding an SDK connection. They now require byte equality for cold native open and every original prefix byte after rebinding, allow only validated new connection custom entries, require a created generation, unchanged auth-original counts and exact unchanged provider/tool/mutation counts. Staged drivers select that tree's public SDK export. The five focused corrections and final full source/stage pass; earlier failures are not retroactively qualified.

Preceding published **`897fdceace4ed641eb4aaabd98a109ddefcd8b74`** has **21 hosted successes and one verified in-progress Windows ARM64 job** at observation: [114368313983](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38104817868/job/114368313983), installing/repairing/removing the shared application candidate. It was not restarted or manually cancelled. Fresh matching-head hosted/platform/package gates remain required.

Next: full structured/live MCP health, safe existing-session log/discovery option application, representative live OAuth/refresh/search/Playwright/Comfy/Blender/Unreal and arbitrary stream/drop failures with canonical causal IDs. Every accepted P0/P1 requirement remains binding: full provenance/global/legacy/attachment history and performance; embedded/live routing/resources/Hindsight; authoritative integration receipts; actual Resonant Voice/audio; wiki/search; plans/jobs/delegation; Home/mobile/multiple windows; and complete platform/package/physical installed/update/rollback/privacy acceptance. Preserve DSH, historical/private work, canonical dirty main, selected releases and approved UI/model/speech/GPU choices. Do not merge/promote/select a release, retire DSH or complete the full goal from this checkpoint. Earlier dated checkpoints below retain historical scope.

## October 11 revisioned MCP configuration checkpoint

Tested implementation source: **`c6e30c3095a235b2b52b8148f81d5b3eecc6337a`**, qualified **11 October 2026**. The following qualification commit changes documentation only. [The owning contract](MCP-TRANSPORT.md#revisioned-operator-configuration) extends existing Native Settings/Harness MCP dialogs with enable/disable, codemode/deferred/direct/hidden exposure and a private JSON editor. Public registration-only preparation starts no transport/command/AgentSession. Atomic revision-checked profile saves preserve unrelated fields for targeted controls, reject inherited/non-present server names and check namespaces owned by approved extensions before writing. Public registration events settle in every loaded Native session through its existing loop; setup errors are generic rather than credential-bearing notices.

The existing management lease covers validation/save/application and excludes Native turns/new loads/queue continuation; configuration does not send a prompt, execute an MCP tool or resume waiting prompts. Safe private no-replay receipts retain parameter digests, write-attempt/saved revision, applied/expected session counts and pending-option status, with not-saved/partial/unknown outcomes. Cancel before save can prevent it; after save actual application finishes under the lease without a rollback claim. SIGKILL restores interrupted/unknown receipts without reapplying them. Partially applied loaded owners refuse prompts until an explicit configuration action settles them. The public SDK captures log destination/automatic codemode policy at load, so those option changes are explicitly pending for existing sessions and apply on new session/owner load. Full structured service/credential health is unverified; registration-event settlement is not health success.

Final source Node: **742 cases/740 passes/two existing optional skips**; final ordinary unselected bundled Node **24.19.0** stage: **120 passes**, no skips; Native Python: **872 cases/835 passes/37 existing skips**. All have zero failures. Actual SDK/private IPC fixtures qualify two loaded conversations, stale/invalid/foreign-namespace rejection, preserved fields/mode-0600 storage/private inspection denial, held initialization/Cancel, interruption/no replay and new-owner options. Real Qt/Chromium controls/editor use the private owner with zero inference/tool calls; a separate explicit turn performs one ordinary tool read. This is synthetic protocol/UI evidence, not physical OS, real accounts/services or installed acceptance.

Build/type/shader/design/version, whitespace and tracked/history public-source checks pass. All **305 compiled files** match ordinary stage 12; all **19,088 production dependency files**, **709 license files**, locks/generated distribution records and Node/esbuild/Photon/QuickJS hashes match preceding stage 11. Normal production staging/strict Debian native scanning retain **126 npm instances** and four native components, with no overlay, added supplier source/dependency or changed notice. Final source/staged/Python/producer handles exit normally. Four exact temporary-alias dictation brokers with independently verified synthetic HOME/XDG/dictation-state paths receive graceful SIGTERM and are verified gone; no live alias matches remain, then the verified owned interpreter alias is removed. Owner-installed speech/models/GPU settings are untouched.

Retained fixture failures/corrections: the first inspector denial used an incorrect HTTP route/token parameter and observed 405; the corrected actual `/api/rpc` route returns a read-only error. The first stage inventory checker used a nonexistent root native record after its compiled/dependency/license comparisons; final verification reads actual `licenses/native-components.json`. The first broader staged suite had **119 passes/one failure** at the configuration prompt-exclusion assertion. A stronger check proved that the scenario did not reach the held OAuth metadata request. The corrected fixture holds the actual MCP initialization POST for a configured-header server, confirms wire admission before Cancel/interruption, and releases all held requests. Original two-second server and 15-second fixture deadlines and every cancellation/lease/no-replay assertion remain. Earlier failing evidence is not retroactively qualified. The final own-key admission guard adds explicit inherited-name rejection; final full source/stage checks include it.

Next: complete structured MCP connection-health coverage, existing-session log/discovery option application through a safe public lifecycle, representative live OAuth/refresh/search/Playwright/Comfy/Blender/Unreal, pre-dispatch auth-provider/other stream failures and canonical causal IDs. Every accepted P0/P1 gate remains binding: complete provenance/history/performance; embedded/live routing/resources/Hindsight; authoritative integration receipts; actual Resonant Voice/audio; wiki/search; plans/jobs/delegation; Home/mobile/multiple windows; full platform/package/physical installed/update/rollback/privacy acceptance. Preserve DSH, historical/private work, canonical dirty main, selected releases and approved UI/model/speech/GPU choices. Do not merge/promote/select a release, retire DSH or mark the full goal complete from this checkpoint. Earlier dated checkpoints below retain historical scope.

## October 11 explicit MCP management checkpoint

Tested implementation source: **`f09e76cc9473a79993d0fd63343f2b54fb9badef`**, qualification recorded **11 October 2026**. The following qualification commit changes documentation only. [The owning contract](MCP-TRANSPORT.md#explicit-operator-management) provides Native **Settings → MCP servers** and Harness sign-in/sign-out/reconnect controls through the captured public Pi 1.1.0 factory command handler and existing AgentSession command context. Management sends no prompt/provider request and executes no MCP tool. Browser-only MCP stays unavailable; cold catalog reads do not load/connect. Native stays sequential.

Private bounded receipts save admission before dispatch, retain IDs across restart and refuse replay. A host lease excludes overlapping management and Native turns/queue continuation/new owner loads; waiting prompts are not resumed by sign-in. Operator-only authorization links and concealed pasted redirects are transient and absent from retained evidence/model input. The public SDK owns OAuth metadata, exact state/redirect/PKCE validation, credentials and rotated-token persistence. Cancel/Stop/context closure keep the lease until the actual handler settles and cannot undo credentials already changed. Stop acknowledges management cancellation even without a model turn. Interrupted receipts restore **unknown** without replay; storage/notification gaps, a two-minute input wait and the 256-receipt no-eviction limit are explicit. SDK-reported command success is not current credential health.

An actual SDK-owner OAuth baseline saved rotated credentials but returned a failed reconnect because eager metadata reset closed initialization. The public transport now drains admitted requests and permits a successful auth callback/SDK metadata retry to finish; failed callbacks still reset and dispatched tools retain their no-resend guard. Loopback fixtures qualify PKCE, callback/pasted redirects, foreign-state rejection, token rotation/persistence, 0600 credentials, sign-out, early/late cancellation, Stop and SIGKILL/restart, followed by a separate single explicit read. Actual production Qt Window/Settings and Chromium controls qualify the same private owner and controller/read-only guards. This is synthetic protocol/UI evidence, not real-account consent or physical installed use.

Final source Node: **735 cases/733 passes/two existing optional skips**; final ordinary unselected bundled Node **24.19.0** stage: **113 passes**, no skips; Native Python: **872 cases/835 passes/37 existing skips**. All have zero failures. Build/type/shader/design/version, whitespace and tracked/history public-source checks pass. All **302 compiled files** match the stage; all **19,088 production dependency files**, **709 license files**, locks/generated distribution records and Node/esbuild/Photon/QuickJS hashes match the preceding ordinary stage. Normal production staging and strict Debian native scanning retain **126 npm instances** and four native components without an overlay or changed supplier source/notice/dependency. Source-side SDK drivers select staged managed factories/public exports. All final test handles exit normally; no exact owned synthetic broker matches remain, and the verified temporary Qt interpreter alias is removed after tests.

Fixture corrections: the initial explicit read lacked its managed read-only-tool declaration and was correctly blocked; the synthetic reader is now declared without relaxing product permissions. Chromium preparation waits for the document, safely quotes selectors and loads a fresh inspection document instead of merely changing an operator URL fragment. The first broad run had **732 passes/one Native fixture failure/two skips** at reconnect settlement; its log did not prove a sole trigger. Qt preparation now waits for enabled/visible controls within the same deadline and dispatches one click, retaining every settlement assertion. The first stage-verification formatter used the wrong npm inventory filename after byte comparisons; final verification reads generated `npm-components.json` and passes. Product behavior, assertions and deadlines are not relaxed by these corrections.

Previous published **`60b9055256e79179a14157ce84bea795eb08a90a`** has **20 hosted successes and two verified-live Windows native runtime jobs** at observation: [x64](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38101622061/job/114361034999) and [ARM64](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38101622061/job/114361034992). No live job was manually restarted. Fresh matching-head hosted/platform/package checks remain required.

Next: public configuration/enable/disable/exposure controls, structured connection-health coverage, representative live OAuth/refresh/services, pre-dispatch token-provider/other stream failures and complete canonical causal linkage. The full accepted P0/P1 scope remains binding: provenance/history/performance; embedded/live routing/resources and Hindsight; authoritative integration receipts; actual Resonant Voice/audio; wiki/search; plans/jobs/delegation; Home/mobile/multiple windows; and full platform/package/physical installed/update/rollback/privacy acceptance. Preserve DSH, private/old work, selected releases and approved models/speech/GPU placement. Do not merge/promote/select an owner release, retire DSH or complete the full goal from this checkpoint. Earlier checkpoints below are historical.

## October 11 recorded MCP authorization checkpoint

Tested implementation source: **`ef130ebaac97f20f53bf443f8994d91a0d390deb`**, qualification recorded **11 October 2026**. The following qualification commit changes documentation only. [The owning contract](MCP-TRANSPORT.md#recorded-authorization-requirements) records private native `augmentor-mcp-authorization/1` metadata before deferred auth errors, independently of caller timeout/cancellation and optional diagnostic capture. Loaded inspection distinguishes branch-scoped saved observations from unsaved append gaps; Native displays generic notices. Statuses are historical HTTP observations, not current credential health or execution authority. Cold SDK restoration preserves saved originals with no inference/replay; missing saves cannot be reconstructed. Blank sessions keep the SDK's deferred file-creation policy. Bodies/headers/URLs/scopes/tokens are excluded from these entries and model context.

Public request-ID tracking now includes metadata/resources. Actual SDK baselines reproduced a resource auth error discarding a tool receipt and a tool auth error discarding a resource receipt; the final factory preserves both. The tested GET baseline retained its tool receipt but lacked a saved requirement, so it is not evidence of a reproduced GET receipt loss. HTTP JSON-RPC POST/GET authorization boundaries at the configured MCP URL protect admitted requests before SDK close handling; non-RPC refresh responses, even at that URL, are excluded. New tools during drain are refused before dispatch without queue/replay, and unauthorized cancellation cannot wait on its own POST. Native stays sequential; SDK parallel mode is selected only in the synthetic driver. Pre-dispatch token-provider exceptions and arbitrary stream/drop failures remain distinct unresolved work.

Final product broader checks: **726 source Node cases/724 passes/two existing optional skips**, zero failures; ordinary unselected Node **24.19.0** stage: **104 passes**, zero failures/skips. A subsequent **fixture-only credential-directory correction** passes **39 focused cases in source and 39 in that stage**; compiled product bytes do not change. All **299 compiled files** match the stage. All **19,088 production dependency files**, **709 license files**, locks/catalog/generated records and Node/esbuild/Photon/QuickJS hashes match the preceding ordinary stage; strict Debian native scanning passes with **126 npm instances** and four native components. Build/type/shader/design/version, authored whitespace and tracked/history public-source checks pass. No dependency, supplier notice, native executable or copied source is added. The direct SDK driver remains in source and selects staged managed factories/public MCP exports. Current Python evidence is actual offscreen Qt integration; earlier Python unit suites stay tied to their recorded revisions. All final test processes exit normally. No synthetic broker matched the owned interpreter/server paths after completion; the verified owned Qt interpreter alias was removed.

Fixture corrections are explicit: initial metadata calls used codemode exposure and reached an unavailable root resource tool; direct exposure qualifies the actual resource pipeline. Rejected script results now print their real error strings rather than serializing errors as empty objects. The Native notice assertion follows the actual history `event.data` wrapper. A narrow fault injection throws only from the public SDK authorization-custom-entry append method; it is not proof of a physical disk fault. The first inventory comparison preceded generation of `native-components.json`; the actual strict scanner generates it before final byte comparison. These corrections do not change product execution modes or relax deadlines.

Credential isolation correction: `DefaultResourceLoader.agentDir` alone did not relocate Pi's default MCP credential store in the initial direct SDK fixtures. They created an empty default **`mcp-auth.json`**; its unchanged creation/modification metadata and exact two-byte empty-object contents were verified before that fixture-created file was removed. No credential contents existed in that file. Both direct SDK drivers now explicitly bind **`PI_CODING_AGENT_DIR`** to their temporary directory, verify the empty synthetic auth store there and restore the prior process environment. The final 41/41 focused checks qualify this stronger fixture boundary. Earlier default-store isolation claims are not qualified by their passing counts. Native product entry points already select the managed private SDK directory. Owner-selected applications/releases, models/speech/GPU placement and histories remain outside this source checkpoint.

Previous published **`77c93f7331f0455230e15bc9770d4704af370c3c`** has **21 hosted successes and one verified-live Windows ARM64 job** at observation: [native runtime](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38099200563/job/114353253149). Debian and the previously failing Context fixture pass at that head; the older failure's precise trigger/sole cause remains unproved. No live job was manually restarted. Fresh matching-head hosted/platform/package evidence remains required.

Next: public SDK MCP manager controls in the actual product surfaces, live OAuth/refresh/rotated-token persistence and representative search/Playwright/Comfy/Blender/Unreal services; pre-dispatch auth and other connection failures; complete canonical causal linkage and history/performance. The full accepted P0/P1 scope remains binding: embedded/live routing/resources and Hindsight; authoritative integration receipts; actual Resonant Voice/audio; wiki/search; plans/jobs/delegation; Home/mobile/multiple windows; and full platform/package/installed/update/rollback/privacy acceptance. Preserve DSH, old/private work and owner-approved settings. Do not merge/promote/select an owner release, retire DSH or complete the full goal from this checkpoint. Earlier checkpoints below are historical.

## October 11 MCP authorization and Context pointer checkpoint

Tested implementation source: **`e4328bde20a08c7ad0ce14c2188e6d1f5336de6f`**, qualification recorded **11 October 2026**. The following qualification commit changes documentation only. [The owning MCP contract](MCP-TRANSPORT.md#authorization-errors-and-parallel-receipts) records an actual public SDK parallel-session baseline that lost a delayed sibling receipt when a typed OAuth error closed its client. The managed public transport now defers that error until active tool calls and outgoing cancellation notifications settle, excluding known auth failures from mutual waits. One/two distinct scope failures retain a healthy SSE receipt and the SDK sign-in result without resending an original call. Generic refresh exceptions produce sanitized unknown HTTP outcomes; original HTTP bodies remain private native evidence. Native's real owner remains sequential and separately qualifies the actual OAuth error and a subsequent explicit read. No SDK-private import, extra agent loop, dependency or native executable is added.

Final full source: **718 Node cases/716 passes/two existing optional skips**, zero failures. Fresh ordinary unselected Node **24.19.0** stage: **96 passes**, zero failures/skips, including actual SDK/private IPC/MCP, offscreen Qt, loaded Browser, Harness and ws fixtures. All final test processes exit normally. All **296 compiled files** match the stage and all **19,088 production dependency files**, locks/catalog/selected Pi MIT and Node notices, generated distribution records and npm notices match the preceding ordinary stage. Inventory remains **126 npm instances**; strict Debian native scanning passes with unchanged Node/esbuild/Photon/QuickJS versions and all four executable hashes. Build/type/shader/design/version, authored whitespace and tracked/history public-source checks pass. Public-client fixtures load the selected artifact's declared public ESM exports; the parallel SDK session driver remains in source and selects the staged managed factories. Current Python evidence is actual Qt integration; earlier Python unit suites remain tied to their recorded revisions.

Previous published **`bcf4b365bf530d99396ac9937136fac625bc0930`** has **14 registered hosted successes, one failure and two skips** at observation. Its [Debian job](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38097506936/job/114346621734) failed at the Context fixture's pointer hit check for **Recent entries**. The log did not retain target geometry, so the exact trigger remains unproved. Context preparation now reobserves and scrolls a changed target within its existing deadline, checks the real center hit and dispatches one mouse press/release only after readiness. An independently authored actual Chromium fixture replaces the control with an offscreen button during animation-frame rendering: the original receives zero clicks and its replacement exactly one real pointer click. Readiness failures now include geometry diagnostics. Product layout, functional assertions and deadlines are unchanged. Local passes do not retroactively qualify the old job or establish its sole cause; fresh matching-head hosted/platform/package checks remain required. No old job was manually restarted.

Fixture corrections are retained as evidence: the initial Native auth case mistakenly lacked codemode exposure, then waited for a parallel sibling despite Native's deliberate sequential policy; the final fixture uses codemode and qualifies sequential reconnect, with parallel proof in the separate actual SDK session. Three initial public-client assertions used the wrong abort error name and were strengthened to public-class checks. The first staged lifecycle run had **92 passes/three failures** because source/stage exported classes had different module identities; loading the selected public ESM exports corrects that fixture. A CommonJS resolver attempt also failed on this ESM-only package before tests ran. Final source/staged runs cover the corrected fixtures without changing product mode or relaxing timeouts. After test completion the verified owned temporary interpreter symlink/directory was removed. Two independently verified synthetic dictation brokers were identified by exact interpreter/`-B`/server arguments and synthetic HOME/state paths, terminated and confirmed exited; the initial two-argument command check had missed their `-B` argument.

Next MCP work remains **persisted authorization reporting when the failed caller times out/cancels**, **metadata/resource/server-to-client GET auth closure** and **new-call admission during drain**, followed by live OAuth controls/refresh/rotated-token persistence and representative services. The full accepted P0/P1 migration stays binding: complete causal provenance/history/performance; embedded/live routing/resources; live Hindsight; authoritative integration receipts; actual Resonant Voice/audio; wiki/search; plans/jobs/delegation; Home/mobile/multiple windows; and full platform/package/installed/update/rollback/privacy acceptance. Preserve DSH, private/old work, owner-selected releases and approved model/speech/GPU placement. This is a source candidate; do not merge/promote/select an owner release, retire DSH or complete the full goal from this checkpoint. Earlier checkpoints below are historical.

## October 11 retained HTTP excerpt checkpoint

Tested implementation source: **`91080a3a36ee5640b4527c335afb3e3b2d4b7308`**, qualification recorded **11 October 2026, 00:09 UTC**. The following qualification commit changes documentation only. [The owning MCP guide](MCP-TRANSPORT.md#agent-recovery-of-retained-http-bodies) now admits `augmentor-mcp-transport/1` HTTP bodies through the existing public branch-scoped `tool_result_excerpt`. Listing exposes metadata only; an explicit read returns up to 2,048 code points with literal Unicode search/paging, complete/partial/unavailable coverage, retained byte count/digest and any retention reason. End-of-prefix does not claim a complete HTTP body. Binary-like text remains withheld. Native entry IDs, transport request IDs and canonical agent tool IDs remain distinct; full causal linkage is still open.

Admission validates the bounded retained prefix's shape, canonical base64, byte count, SHA-256 and exact UTF-8 decoding. Corrupt/malformed entries or another custom type are not admitted; abandoned futures and other conversations stay outside `SessionManager.getBranch()`. Reads preserve native original entries and cannot resend the action. The actual SDK/private-owner fixture reconnects for a new explicit read, lists the failed HTTP original, then retrieves its text. The body is absent from provider requests before that excerpt read, appears afterwards as an ordinary tool result, and the failed mutation count remains one with diagnostic capture disabled. Original parameters/base64/transport headers are excluded from the agent response. Explicitly retrieved body text remains private historical evidence, not authority or proof of action completion.

Final full source: **708 Node cases/706 passes/two existing optional skips**, zero failures. Focused public transport/actual MCP owner/excerpt: **22 passes**. Fresh ordinary unselected Node **24.19.0** stage: **86 passes**, zero failures/skips, including actual SDK/private IPC/MCP, offscreen Qt, loaded Browser, Harness and ws fixtures. Unit excerpt implementations are selected from the stage; the public SDK test driver/authored fixtures remain in source. All **296 compiled files** match the stage. All **19,088 production dependency files**, locks/catalog/selected Pi MIT and Node notices, generated distribution records and npm notices match the preceding normal stage. The inventory remains **126 npm instances**; strict Debian native scanning passes with unchanged Node/esbuild/Photon/QuickJS versions and all four executable hashes. Build/type/shader/design/version, authored whitespace and tracked/history public-source checks pass. No new dependency, native executable or copied source is added; original MIT attribution and approved UI/layout remain unchanged.

The first wider run incorrectly used system Python: its missing `PySide6.QtTest` caused eleven reported failures including the failed parent case. That process exited; the corrected run uses the existing isolated project interpreter and unchanged fixtures/deadlines. An initial staging helper expected a nonexistent `licenses/node/` directory; copying the actual `licenses/node.txt` and tracked notices completes the stage before testing. The completed source/staged test processes exit normally. Two independently verified ephemeral synthetic dictation brokers exit after exact command/environment checks, then their owned interpreter alias is removed. Native/Browser Python unit evidence remains scoped to earlier revisions; current actual Qt/loaded-Browser integration is qualified separately.

Previous published head **`a909075e2d89a4bb2daa6ed6b1fee0f59f67a4bf`** has **15 hosted successes and five registered in-progress jobs**, no failure, at observation: [macOS 14 bundled runtime](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38096906395/job/114344737034), [macOS 26 bundled runtime](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38096906395/job/114344737074), [Windows x64 native runtime](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38096906388/job/114346021797), [Windows ARM64 native runtime](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38096906388/job/114346021782) and [Debian](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38096906394/job/114344807088). No live job is manually restarted; fresh matching-head hosted qualification remains required. Prior failed Debian readiness evidence stays historical and its precise trigger/sole cause remains unproved.

Next MCP work: auth-provider exceptions and parallel authorization/cancellation/timeout combinations, actual OAuth controls/refresh and representative live search/Playwright/Comfy/Blender/Unreal. The entire accepted P0/P1 migration remains binding: complete causal provenance/history/performance; embedded/live routing/resources; live Hindsight; authoritative integration receipts; actual Resonant Voice/audio; wiki/search; plans/jobs/delegation; Home/mobile/multiple windows; and full platform/package/installed/update/rollback/privacy acceptance. Preserve DSH, private/old work, owner-selected releases and approved model/speech/GPU placement. Do not merge/promote/select an owner release, retire DSH or complete the full goal from this checkpoint. Earlier checkpoints below are historical; their HTTP excerpt gap is resolved by this follow-up only.

## October 10 MCP failed-acknowledgment checkpoint

Tested implementation source: **`e4cb3f34637c01fa4004894432764f1bb8c060fb`**, qualification recorded **10 October 2026, 23:57 UTC**. The following qualification commit changes documentation only. [Managed dispatch evidence](MCP-TRANSPORT.md) owns the public `createTransport` hook, request/status boundaries, private originals, concurrency scope and remaining OAuth work. An actual SDK-owner fixture reproduced **two mutations from one logical HTTP tool call** after a 404 acknowledgment. The final guard converts failed dispatched tool responses into an unknown outcome without a resend, uses manual tool redirects and retains SDK credential refresh/challenges without replaying the failed call. Root and nested expiry, 401/403/500/drop/redirect cases each retain one mutation. A later explicit read reconnects through the same AgentSession. Normal metadata/resource auth/retries, stdio and SDK session/tool ownership remain; no second agent loop or private SDK import is introduced.

Native **`augmentor-mcp-transport/1`** entries preserve failed HTTP replies independently of diagnostic capture and provider context: actual parameters/status, exact retained body bytes/base64 and prefix SHA, decoded text, complete/partial/unavailable coverage. Body retention is at most **1 MiB/500 ms**; transport headers, their bearer credentials and configured URLs are not copied. The actual owner recovers a complete original with capture off, with the error body absent from model requests. Native save failure has an explicit gap message. Public response/cancellation listeners preserve concurrent SSE receipts before a guarded reset. Auth-provider exceptions still use the SDK's own close path; parallel authorization failures, cancellation/timeout combinations and agent `tool_result_excerpt` access to these separate HTTP originals remain work. Transport request IDs are not claimed as canonical agent tool IDs; complete causal provenance remains open.

The directly declared public `@earendil-works/pi-mcp` **1.1.0** was already locked; the dependency graph and **126 named npm instances** remain. The selected MIT config resolver is verified against pinned upstream and the npm source map, source SHA **`0f53dad47fe5d5d8837c022b7951ccd3bd5a9b577bd662f0986272110e83bcc7`**; its only source edit uses public `getShellConfig`. Original attribution/license is preserved. Resolution retains environment/escape/trusted-command/platform behavior with sanitized failures. Existing root/catalog/selected MIT notices, **23 retained QuickJS artifact pins** and **four common-stage native hashes** remain; only root dependency declarations/locks change.

Final full source: **704 Node cases/702 passes/two existing optional skips**. Focused MCP/public-transport: **11 pass**; published-port readiness: **one pass**. Fresh ordinary unselected Node **24.19.0** stage: **75 passes, zero failures/skips**, including actual SDK/private IPC, MCP, offscreen Qt, loaded Browser, Harness and ws fixtures. All **293 compiled files** and final locks/catalog/selected notices match the stage. QuickJS/prerequisite/license contracts are **eight/four/seven passes**. Build/type/shader/design/version, whitespace and tracked/history public-source checks pass. No overlay is used and the native inventory remains Node/esbuild/Photon/QuickJS. Full source/staged processes exit normally; two independently verified ephemeral synthetic dictation brokers exit before the owned interpreter alias is removed. Native/Browser UI sources and approved layout are unchanged; Python unit evidence remains scoped to earlier revisions, supplemented by actual current Qt/loaded-Browser integration fixtures.

The first same-session reconnect fixture waited on a different selected event subscription; resubscribing to the target conversation fixes that fixture at unchanged deadlines. Previous published head **`0760c200137e4bf5e7a55474e6628e1f950a68b4`** has **18 hosted successes, one failure, two skips and one running Windows ARM64 job**, [114338736650](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38094627300/job/114338736650), at observation. Terminal [Debian job 114338114856](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38094627390/job/114338114856) failed in a real Harness fixture with `ECONNREFUSED 127.0.0.1:80`. Old readiness accepted empty port-file contents. Eight Chromium fixtures now require a valid published port/browser record and actual page response within their existing waits; a deterministic real-HTTP case rejects empty/partial/invalid records. CI did not retain the port file, so its exact trigger/sole cause is unproved. Local passes do not retroactively qualify that job. No live job is restarted; fresh matching-head hosted checks remain required.

Next work includes the stated HTTP-original excerpt/auth/parallel/cancellation gaps, actual MCP OAuth UI/refresh and representative live search/Playwright/Comfy/Blender/Unreal. The entire accepted P0/P1 migration remains binding: complete causal provenance/history/performance; embedded/live routing/resources; live Hindsight; authoritative integration receipts; actual Resonant Voice/audio; wiki/MCP/search; plans/jobs/delegation; Home/mobile/multiple windows; and full platform/package/installed/update/rollback/privacy acceptance. Preserve DSH, private/old work, selected releases and approved model/speech/GPU placement. Do not merge/promote/select an owner release, retire DSH or complete the full goal from this checkpoint. Earlier checkpoints below are historical.

## October 10 minimal QuickJS packaging checkpoint

Tested implementation source: **`d05043c153241d92d4fd96193546f6f60f1c5d86`**, qualification recorded **10 October 2026, 23:18 UTC**. The following qualification commit changes documentation only. [The engine guide](QUICKJS-ENGINE.md) owns pinned public inputs, static source/notices, repeat-build evidence and platform scope. Normal production staging now replaces npm QuickJS-WASI 3.6.2's engine with the retained **638,390-byte** source rebuild, SHA-256 **`79505123d7f65bd01202f41b40c2166952454950573402ef23b0bbf557775c82`**. Full QuickJS-WASI/NG/WASI-libc source archives, the selected LLVM builtins subtree, original notices, SDK input hashes and normalized link evidence accompany it. Engine/interface sources are unmodified; **SDK libraries are not independently rebuilt**. The replacement explicitly differs from the npm executable. Five optional WASM extensions remain excluded. All platform stages verify paired hashes; the strict Debian scanner requires the active engine and still rejects unknown executables. Supplier bytes/whitespace are preserved rather than rewriting notices under Augmentor's license.

The ordinary unselected production stage passes **64 cases, zero failures/skips**, using bundled **Node 24.19.0** and the retained rebuild with **no diagnostic overlay**. Actual SDK MCP stdio/HTTP/codemode, private IPC, offscreen Qt, loaded Browser, Harness controls and ws boundaries use independently authored synthetic fixtures. Final fresh staging passes; **19,088 production dependency files** plus override/exclusion/prerequisite records and generated notice bytes match the tested stage. All **287 compiled files**, locks and catalog match; the **126 named npm instances** remain. The tested common stage's strict inventory has **four components: Node, esbuild, Photon and QuickJS**; full installers additionally inventory their platform/dictation components. Two builds from separate freshly extracted directories produce identical bytes for **all 23 retained files**; their staged Git blobs also match the pins. ABI declarations match npm's **12 imports/450 exports**. The source dependency's original npm WASM remains unchanged. The final suite processes exit normally and the verified-unused owned Qt interpreter alias is removed.

Final focused packaging contracts: **eight pass**, covering executable/source/static-notice tampering and absence, forged records, nested import resolution, optional/foreign native payloads, path/version/symlink boundaries and selected tracked Git export. Existing Codex prerequisite/unknown-native contracts **four pass**, npm-license contracts **seven pass**, and native-notice source contracts **one pass**. Python compilation, build/type/shader/design/version, authored whitespace and tracked/history public-source checks pass. An added symlink fixture initially expected a later error message; resolution already rejected the escaped path before writes. Its corrected assertion and a separate optional-extension preflight fixture prove early refusal and untouched targets. Previous full runtime/UI unit results remain historical; runtime/UI sources and compiled bytes are unchanged by this packaging slice.

Previous published head **`b40ec58e5417375d08f5d0e7fd578cb6c5f8398a`** has **21 successful hosted checks and one running Windows ARM64 job**, [114331513600](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38092215243/job/114331513600), at this observation. No live job is restarted. Fresh matching-head hosted checks remain required after publishing this implementation and qualification; prior-head results do not qualify the new revision.

Next necessary work includes MCP OAuth UI/refresh and expired-session/tool retry/auth/drop failure qualification, Browser MCP scope, and representative live search/Playwright/Comfy/Blender/Unreal. The full accepted P0/P1 migration remains binding: complete causal provenance/history/performance; embedded/live routing/resources; live Hindsight; authoritative integration receipts; actual Resonant Voice/audio; wiki/MCP/search; plans/jobs/delegation; Home/mobile/multiple windows; and full platform/package/installed/update/rollback/privacy acceptance. Preserve DSH, private/old work, selected releases and approved model/speech/GPU placement. Do not merge/promote/select an owner release, retire DSH or complete the full goal from this packaging checkpoint. The prior excluded-engine probe and next-step statements below are historical and superseded by this checkpoint.

## October 10 managed MCP source checkpoint

Tested implementation source: **`fcdbf3ae66aa522a3c09b12e1b1ba8c6b2b2e848`**, qualification recorded **10 October 2026, 22:37 UTC**. The following qualification commit changes documentation only. Native Pi now binds managed MCP/direct/deferred/codemode/resources through the public 1.1.0 SDK, with exact owned read-only declarations, SDK transport, existing approvals/Stop and no new agent loop. Public nested emitters join the ledger after call hooks/before result transforms, including with optional resource hooks absent. A real lost-ack mutation previously replayed twice; final fixtures confirm one dispatch and an unknown outcome despite misleading input/result transformations. Root MCP/nested SDK originals are copied into native `augmentor-tool-original/1` custom entries, independent of capture, with full structured MCP text/excerpt recovery, images, explicit format/63-MiB gaps and no silent model-context insertion. Browser-only MCP is unavailable. [The owning guide](AUGMENTOR-HARNESS.md#managed-mcp-and-preserved-tool-originals) records configuration, public-emitter upgrade scope, bounded/cold catalog reads, privacy/retention and failures.

Final full source: **693 Node cases/691 passes/two existing optional skips**; focused source **25 pass** and final updated wire fixture **one pass**; packaging prerequisite/unknown-native contracts **four pass**. Type/build/shader/design/version, whitespace and tracked/history public-source checks pass. The ordinary unselected Node **24.19.0** stage has **63 passes/one MCP failure** because QuickJS native assets are deliberately excluded. An exact **637,405-byte** excluded engine overlay, SHA-256 `d4c9375f2b1ca4dc95f72c8aa2982a7a9951ac8011490d79c6582df732b4bbd9`, produces **64 passes** including actual SDK/Qt/loaded Browser/Harness/ws/MCP. It is removed in `finally`; **107 runtime/observation/Harness files**, root locks/catalog/selected MIT notices, **126 named npm instances** and the original **three native hashes** are verified. **This is an execution probe, not distribution/native source-notice qualification.** No new binary is admitted, and the candidate remains unselected. Two confirmed ephemeral synthetic dictation fixtures exit before the owned temporary interpreter alias is removed.

Next necessary work: qualify the minimal QuickJS-WASI engine's pinned QuickJS-NG/WASI SDK libc/emulation/compiler-runtime source/notice closure and update the strict native inventories before packaged codemode can pass. Pinned Makefile requires WASI SDK 32; the README's v30 example is not asset-build evidence. Optional `.so` WASM extensions stay excluded until required/qualified. Also qualify MCP OAuth UI/refresh, expired-session/tool retry/auth/drop failure cases, Browser scope and representative existing live search/Playwright/Comfy/Blender/Unreal. Do not bypass the native gate by copying only a package MIT notice or keep the diagnostic overlay in a distributable stage.

Previous `bb5afbafdcffc3a0242f2698a60dd46eb865721e` has a terminal [Debian real-pointer hit failure](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38088759597/job/114320934869), with sole cause unproved; current fixture centers/re-resolves the control after two painted frames and retains actual-hit assertions and unchanged deadlines. Prior observation has **16 successes, one failure, two skips and three registered live jobs**, without restart. Fresh matching-head and physical/installed gates remain required.

The entire accepted P0/P1 migration remains binding: complete causal provenance/history/performance; embedded/live routing/resources; live Hindsight; authoritative integration receipts; actual Resonant Voice/audio; wiki/MCP/search; plans/jobs/delegation; Home/mobile/multiple windows; and full platform/package/installed/update/rollback/privacy acceptance. Preserve DSH, private/old work, selected releases and approved model/speech/GPU placement. Do not merge/promote/select an owner release, retire DSH or complete the full goal from this source checkpoint. Earlier checkpoints below are historical.

## October 10 saved-original search checkpoint

Tested implementation source: **`861c553f8c7b2c1d36792749948a38d6d2d79e42`**, qualification recorded **10 October 2026, 21:43 UTC**. The following qualification commit changes documentation only. Managed `session.originalSearch`/`session.originalRead` now expose selected Pi ancestry, all branches in the same Pi file and separate raw display originals, independent of diagnostic capture. Signed cursors resume partial originals after restart; verified blocks and optional source/entry hashes guard excerpts. V2 derivatives preserve compatible v1 keys/page cursors. Search scans at most 1,000 records/512 KiB of verified source blocks per call; first/stale/damaged indexing streams the source and reports those bytes separately. [The owning record](AUGMENTOR-HARNESS.md#saved-pi-and-raw-display-original-search) retains matching/range/privacy/format limits, initial fixture failures and remaining search/performance/platform work.

Actual private IPC resumes three-megabyte Pi and finalized-away display records after restart with whole-source reads forbidden, persisted indexes, bounded continued reads, unchanged native/display/diagnostic/body bytes and zero inference. Actual Chromium drives all search scopes, original reads, delayed query/source replies, read-only refusal and diagnostic-clear originals. Final source: **690 Node cases/688 pass/two existing optional skips**; focused pure/UI: **20 pass**; actual IPC/Chromium pair: **two pass**; refreshed unselected stage: **63 pass**, bundled Node **24.19.0**, plus a final staged visual case after the scroll-paint assertion. All final processes exit normally. Build/type/shader/design/version, whitespace and public-source boundary checks pass. **98 compiled runtime/observation/Harness files plus the synthetic fixture driver** match the unselected stage; locks/catalog/selected MIT licenses, **126 npm instances** and **three native hashes** remain unchanged. Native/Browser source is unchanged; previous unit-suite evidence stays scoped, while current Qt/loaded-Browser fixtures use the changed owner. Confirmed ephemeral processes exit and the temporary interpreter alias is removed.

Prior published **`30ab1e0838106779785af91768bbd5614e69e761`** has **21 hosted successes and one registered in-progress Windows ARM64 job**, [114315514290](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38086507570/job/114315514290), at observation, without restart. Fresh matching-head hosted and physical/installed gates remain. Full causal provenance, cross-conversation/legacy/attachment search and representative performance stay open. The entire accepted P0/P1 migration remains binding: embedded/live routing/resources; live Hindsight; authoritative integration receipts; actual Resonant Voice/audio; wiki/MCP; plans/jobs/delegation; Home/mobile/multiple windows; and complete platform/package/installed/update/rollback/privacy acceptance. Preserve DSH, private/old work, selected releases and approved model/speech/GPU placement. Do not merge/promote/select an owner release/retire DSH or complete the full goal from this checkpoint. Earlier checkpoints below are historical.

## October 10 retained diagnostic payload-search checkpoint

Tested implementation source: **`ffa903ca6efce71e66749bd24bc79b655209a347`**, qualification recorded **10 October 2026, 21:08 UTC**. The subsequent qualification commit changes documentation only. `observation.search` provides metadata/payload/combined literal scopes, authenticated retained-range progress across restart and explicit capture/expiry/integrity gaps. Search verifies bounded blocks from existing redacted snapshots; lazy hash-only index rebuild checks their recorded whole-body SHA. Initial/rebuild work and retained-scan work are reported separately. Optional expected-SHA payload reads and the Harness's explicit full-JSON reads guard captured bytes. [The owning record](AUGMENTOR-HARNESS.md#retained-diagnostic-payload-search) preserves matching/snapshot/storage limits, sparse/partial progress, retention, failures and unqualified performance/platform scope.

Actual IPC restarts resume a partially scanned megabyte capture with whole reads forbidden, persisted indexes, bounded source verification, unchanged native/display/diagnostic/body bytes and zero inference. Actual Chromium searches an old three-megabyte fixture, opens a bounded matching excerpt and explicitly reads hash-guarded full JSON; stale foreign replies and real scoped read-only refusal pass. Metadata remains the UI default. Final source: **679 cases/677 pass/two existing optional skips**; final focused pure/legacy/actual-owner: **20 pass**; unselected stage: **63 pass**, bundled Node **24.19.0**, all final processes exit normally. Build/type/shader/design/version/whitespace/private-source checks and **94 compiled runtime/observation/Harness files plus fixture-driver byte comparisons** pass. Locks/catalog/notices, 126 npm instances and three native hashes are unchanged. Native/Browser source is unchanged; their prior unit-suite evidence is explicitly scoped, while final source/staged Qt/loaded-browser fixtures use this owner. Confirmed fixture processes exit and the temporary interpreter alias is removed.

Previous `ae451c8` has **19 hosted successes** and three verified-live jobs, with no restart: Windows [x64](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38085178505/job/114310803677)/[ARM64](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38085178505/job/114310803723) and [installed-packages](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38085178542/job/114312472996). Fresh matching-head and physical/installed gates remain. Full causal provenance and **full original-history search** are still open; diagnostic payload search does not search uncaptured context, native/display originals or external attachments. The entire accepted P0/P1 migration remains binding: representative performance; embedded/live routing/resources; live Hindsight; integration receipts; actual voice/audio; wiki/MCP; plans/jobs/delegation; Home/mobile/multiple windows; and all platform/package/installed/update/rollback/privacy acceptance. Preserve DSH, private/old work, owner-selected releases and approved model/speech/GPU placement. Do not merge/promote/select a release/retire DSH or complete the full goal from this checkpoint. Earlier checkpoints below are historical.

## October 10 native originals and canonical lineage checkpoint

Tested implementation source: **`e0101c734114730393c9bfeba84d9a8825943cd6`**, qualification recorded **10 October 2026, 20:47 UTC**. The subsequent qualification commit changes documentation only. Read-only `session.nativeHistory`/`session.nativeRead` use private entry/identifier/source-block derivatives for loaded/cold original inspection without SDK resume or inference. A reproduced same-size/same-nanosecond rewrite failure is corrected by verifying returned blocks; captured canonical entry hashes guard recorded-source links and continuation chunks. Metadata verifies only header/returned boundary blocks and describes indexed ancestry, not whole-file validation. Opt-in `nativeLineage` records public SDK projection IDs/hashes and exact/ambiguous/unmatched redacted message matches; `sourceProvenance` stays false. [The owning record](AUGMENTOR-HARNESS.md#indexed-native-entries-and-canonical-message-lineage) preserves source bounds, failures, capture-off originals, rebuild limits and platform/installed gaps.

Actual IPC saved-history and SDK/synthetic-provider cases plus rendered 640×900 Chromium qualify recorded-source links, original paging/selection, diagnostic-clear originals, stale/foreign refusal and no inspection inference. Final source: **671 cases/669 pass/two existing optional skips**; focused: **22 pass**; refreshed unselected stage: **63 pass**, bundled Node **24.19.0**, all final processes exit normally. Earlier same-checkpoint unchanged Browser **116 pass** and Native Python **864 cases/827 pass/37 skips** precede the final JS corrections, which final source/staged fixtures cover. Build/type/shader/design/version, whitespace/private-source boundary, 82 compiled runtime/Harness byte comparisons, locks/catalog/notices, 126-package baseline and three native hashes pass. Original native/display bytes stay unchanged.

Prior published `a86f06a` has **21 hosted successes**; ARM64 native job [114301867753](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38081973041/job/114301867753) is verified live, with no restart. Fresh matching-head gates remain. The complete accepted P0/P1 migration stays binding: full causal provenance/payload search/performance; embedded/live routing/resources; live Hindsight; integration receipts; actual voice/audio; wiki/MCP; plans/jobs/delegation; Home/mobile/multiple windows; and all platform/package/installed/update/rollback/privacy acceptance. Preserve DSH, private/old work, selected releases and approved model/speech/GPU settings. Do not merge/promote/select an owner release/retire DSH or complete the full goal from this checkpoint. Earlier checkpoints below are historical.

## October 10 recorded context composition checkpoint

Tested implementation source: **`1d8923586fe70e01a42f95bdbeb9d5fc0d5eca97`**, qualification recorded **10 October 2026, 19:59 UTC**. The subsequent qualification commit changes documentation only. The same Pi 1.1 SDK owner now records opt-in immutable run/input/memory/resource frames and snapshots around aggregate context transforms, converted context and provider hooks. `context/provenance` correlates to the existing effective `model/request`; the additional bodies share an 8 MiB serialized limit and explicit partial states. Exact snapshot changes and known memory return/presence are observed; loaded resources do not prove consumption. `sourceProvenance` stays false. [The owning record](AUGMENTOR-HARNESS.md#recorded-context-composition-boundaries) preserves coverage, privacy, lifecycle, fixture failures and full remaining attribution work.

Context shows these details through existing scoped reads, clears immediately on an empty conversation and drops old request/session replies. Real SDK/synthetic provider and actual Chromium/private-owner checks establish this behavior, read-only refusal and reload without inspection inference; they do not qualify live providers, physical OS use or installed adoption. Final source Node: **660 cases/658 pass/two existing optional skips**; Browser: **116 pass**; focused: **10 pass**; fresh Python/Qt: **864 cases/827 pass/37 existing skips**; unselected bundled-Node-24.19.0 stage: **63 pass**. All final processes exit normally. Build/type/shader/design/version, whitespace, public-source boundary and compiled-stage/lock/catalog/notice byte checks pass. No dependency/native component or selected MIT notice changes; the existing 126-package baseline and all three native hashes remain.

Prior published `08c13fe4bac63b5cbb4078e4ce3cf9704f518b6f` has all **17 hosted checks successful** at this observation; fresh matching-head checks remain required. Initial local attempts retain readiness/hash-document/held-read fixture limitations, system Python missing QtTest and a spaced-interpreter synthetic shebang failure; the existing isolated interpreter and a spaces-free alias are used for final qualification. No production setting/deadline/permission change is introduced.

The full accepted P0/P1 migration stays binding: complete context provenance, native history index and payload search; embedded/live routing/resources; live Hindsight; authoritative integration receipts; actual voice/audio; wiki/MCP; plans/jobs/delegation; Home/mobile/multiple windows; and all platform/package/installed/update/rollback/privacy gates. Preserve DSH, private/old work, selected releases and approved model/speech/GPU placement. Do not merge/promote/select an owner release/retire DSH or complete the full goal from this checkpoint. Earlier checkpoints below are historical.

## October 10 indexed display-history checkpoint

Tested implementation source: `bce7f07dc69d1b1a1dd147e1436b1becb89110fc`, on `feat/augmentor-harness`; qualification recorded 10 October 2026, 19:29 UTC. The subsequent qualification commit changes documentation only.

Loaded and cold Pi `session.history` now use a private derived offset/compaction index. Original sequences, frame limits, tool/partial/empty-final boundaries and suppression of finalized deltas before applying an older cursor remain compatible. Seven pure cases include 100,000-record bounded source paging and 96,002-record bounded group skipping. An actual IPC owner with 2,000 public-SDK-authored saved dialogues proves warm/restarted indexed pages, unchanged native/display bytes and no inference. [The owning record](AUGMENTOR-HARNESS.md#indexed-display-history-with-original-compaction-semantics) records the exact scope, integrity/temporary/crash-tail rules, failure history and remaining native/provenance work. SDK resume/branch/edit/memory initialization still rehydrate full required state; this is a display inspection optimization.

Final source Node: 654 cases (652 pass/two existing optional memory-engine skips); Browser unit: 116 pass; refreshed unselected stage: 62 pass, bundled Node 24.19.0. All final Node/staged/type processes exit normally. Fresh Python/Qt: 864 cases (827 pass/37 existing skips), with unchanged Native Python source; final JS/helper corrections are separately covered by the final source/staged runs. Build/type/shader/design/version, whitespace, public-source boundary and compiled-stage/lock/catalog/MIT notice bytes pass. No dependency or native component is added; the existing 126-package baseline remains.

Initial staged Undo and subsequent source slow-input failures are retained rather than attributed to the former sticky heading. The fixture verifies pointer hit/click delivery and waits for typed/restored input and control cues. A source regression also exposed Codex returning an invalid synthetic tool result before closing, allowing another provider request; the ephemeral check now closes without that result, preserving the exact one-request refusal. Focused 19-case and final source/staged checks pass. No deadline increase or Pi authority relaxation. No source test substitutes for physical/installed acceptance.

Preceding published `667939d` has 20 hosted successes and two verified-live Windows native jobs at this observation: x64 114293845868 and ARM64 114293845778 (run 38078305698). Mac and Debian passed at that prior head. No job was blindly restarted. Fresh matching-head hosted gates remain required; older unproved Mac/GUI failure causes are not declared fixed by these successes.

The complete accepted P0/P1 migration remains binding: native history indexing, payload search and complete context provenance; embedded/live routing and command/resource composition; live Hindsight; integration receipts; actual voice/audio; wiki/MCP; plans/jobs/delegation; Home/mobile/multiple windows; and full platform/package/installed/update/rollback/privacy gates. Preserve DSH, old/private work, owner installations/settings and approved model/speech/GPU placement. Do not merge/promote, select an owner release, retire DSH or complete the full goal from this checkpoint. Earlier checkpoints below are historical.


## October 10 indexed Trajectory metadata checkpoint

Tested implementation source: `4ccbe3fe2d6eec3a1f193166ad2d0cb2206a2f61`, on `feat/augmentor-harness`; qualification recorded 10 October 2026, 19:03 UTC. The subsequent qualification commit changes documentation only.

Retained Trajectory metadata now has private derived offset indexes and bounded literal search beyond the initial page. JSONL remains authoritative; payload bodies, native/display history and complete provenance are explicitly outside this slice. The actual GUI preserves selected records/DOM identity while loading earlier matches and drops delayed foreign replies. Short-window scrolling/height fixes keep the existing control positions. [The owning record](AUGMENTOR-HARNESS.md#indexed-trajectory-metadata-and-search) records limits, 100,000-record bounded paging, original-byte/corruption/retention proof, source/staged GUI evidence and the initial failures/corrections.

Final Linux qualification: 646 Node cases (644 pass/two existing optional memory-engine skips), 116 Browser unit passes, and 61 staged passes with bundled Node 24.19.0. Source/staged processes exit normally. Actual Pi/IPC/HTTP, Native Qt integration, loaded Browser and 780×437/640×900 search use independently authored synthetic inputs. Build/type/shader/design/version, whitespace, public-source boundary and compiled/staged byte checks pass. No dependency/native component was added; locks, selected MIT notices and the existing 126-package catalog baseline remain unchanged. Native Python source did not change; the preceding full 864-case Python suite remains historical evidence, supplemented by current Native integration fixtures.

Preceding `da9beb1` had 17 hosted successes, two downstream skips, two live Windows native jobs (114285195664/114285195633) and one terminal Debian failure (114281116507) at this observation. The Browser fixture incorrectly treated queue Send as idle; it now waits for authoritative selected Host/session idle before reasoning settings. Focused/source/staged checks pass; fresh matching-head hosted gates remain required. Both Mac jobs passed at the preceding head; the older Mac memory failure's sole cause remains unproved. No live job was blindly restarted.

The complete accepted P0/P1 scope remains binding: native/display history indexing, payload search and provenance; embedded/live routing and command/resource composition; live Hindsight; integration receipts; actual voice/audio; wiki/MCP; plans/jobs/delegation; Home/mobile/multiple windows; and all platform/package/installed/update/rollback/privacy gates. Preserve DSH, private/old work, owner releases/settings, model and speech/GPU placement. Do not merge/promote, retire DSH, select an owner release or mark the full migration complete from this checkpoint. Earlier checkpoints below are historical.


## October 10 scoped conversation inspection checkpoint

Tested implementation source: `ffcacf4bd7b829516dd797a34b033b09e1c72716`, on `feat/augmentor-harness`; qualification recorded 10 October 2026, 18:17 UTC. The subsequent qualification commit changes documentation only.

Standalone Pi Native three-dot and Browser Models menus now open the current conversation in the existing Harness with a separate read-only link. The server binds each bearer to one conversation, expires it after four hours and refuses mutations, foreign reads, administration and approval responses before Host dispatch. Read-only watches cannot own approvals or replace an operator watch. The owner starts its loopback inspector lazily; inspection sends no provider request. Context capture remains opt-in and its missing coverage is reported honestly. [The owning record](AUGMENTOR-HARNESS.md#native-and-browser-conversation-inspection) preserves the contract, exact fixture failures/corrections, source/staged evidence and remaining transparency work.

Final local qualification: 640 Node cases (638 pass/two optional memory-engine skips), 116 Browser passes, 864 Python/Qt cases (827 pass/37 existing skips), and 60 staged passes with bundled Node 24.19.0. Actual Pi/private IPC/HTTP, production Qt menu and loaded Chromium Native Messaging/Models/inspector checks verify scoped authority, expiry, unchanged parents, no inference, exact received post-hook Context, reload and a visible read-only cue at 640×900. The final source and staged processes both exit normally. One earlier staged command returned 143 after its assertions passed; its sole cause was not captured, and is recorded without substituting assertion success for normal completion. No dependency was added; 126 production package instances and their notice baseline remain.

Predecessor `fe8c7b6` has 20 hosted successes, including terminal Mac 26 success (38073510871/job 114275749723). Windows x64/ARM64 native jobs 114276782076/114276781990 remain live at this observation and were not blindly restarted. The older Mac memory failure's sole cause remains unproved. Fresh matching-head hosted, physical OS and installed acceptance remain required.

The complete accepted P0/P1 scope remains binding: indexed history/provenance, embedded/live routing and command/resource composition, live Hindsight, integration receipts, actual voice/audio, wiki/MCP, plans/jobs/delegation, Home/mobile/multiple windows and all platform/package/installed/update/rollback/privacy gates. Preserve DSH, private/old work, selected owner releases and model/speech/GPU settings. Do not merge/promote, retire DSH or mark the full migration complete from this inspection slice. Earlier checkpoints below are historical.

## October 10 Pi prompt improvement checkpoint

Tested implementation source: `97376d2a0144f8b158215bdcbca14e335e4b2336`, on `feat/augmentor-harness`; qualification recorded 10 October 2026, 17:52 UTC. The following qualification commit changes documentation only.

The active `feat/augmentor-harness` candidate adds tool-free Pi Improve/Cancel/Undo to standalone Native, Browser and Harness through one isolated SDK draft request and the existing shared instruction service. [The owning record](AUGMENTOR-HARNESS.md#pi-prompt-improvement-across-native-browser-and-harness) records authority/cancellation/receipt/privacy guards, source/staged qualification, tested ref in the follow-up and all remaining scope. No owner installation, model/GPU/speech preference or DSH retirement changes.

Full qualification passes: 638 Node cases (636 pass/two opt-in memory-engine skips), 116 Browser passes, 864 Python/Qt cases (827 pass/37 skips), and 59 distinct staged cases with bundled Node 24.19.0. Actual production Qt and loaded Chromium/Native Messaging/Harness/SDK fixtures verify one selected-model rewrite, no tools/project history, Undo, actual provider cancellation, stale-draft guards and unchanged parents. New private metadata receipts prevent replay and retain no draft/output/instructions/credentials. The root 126-package/native/MIT baseline is unchanged.

Preceding `08db5ac` has 16 hosted successes and one terminal Mac 26 memory refresh failure (run 38071333245/job 114269384703); its sole cause is unproved. The same fixture passes locally at its unchanged deadline. Added phase/pending-call metadata should make the next failure actionable; do not call this a Mac fix. Mac 14 and Debian handles now have terminal success. Fresh matching-head hosted and physical OS/installed gates remain required.

The complete accepted P0/P1 scope remains binding, including live/virtual and embedded routing, command/resource/instruction composition, provenance/indexed history/inspection, live memory, integration receipts, actual audio, wiki/MCP, plans/jobs/delegation, Home/mobile/multiple windows and full platform/installed/update/rollback/privacy acceptance. Preserve DSH and old work; do not merge/promote, select an owner release or mark the full goal complete. Earlier checkpoints below are historical.

## October 10 standalone Native/Browser reasoning checkpoint

Tested implementation source: `0441e4af31540312db2310fa50967f4969230bb3`, on `feat/augmentor-harness`; qualification recorded 10 October 2026, 17:16 UTC. The following qualification commit changes documentation only.

The active `feat/augmentor-harness` candidate now connects Native Settings and Browser Models to the same Pi saved Manual/Adaptive effort and explicit profile mappings as Harness. Browser/Harness share one local form; Native uses the private IPC owner. [The owning qualification record](AUGMENTOR-HARNESS.md#native-and-browser-reasoning-controls) documents capability/context/scope/maintenance guards, neutral defaults, no settings inference, selected MIT attribution and remaining embedded/live routing gates. Existing chat layouts, owner state and speech/GPU preferences remain intact.

Actual production Qt Settings mouse events/Pi socket and loaded Chromium settings/native host/bridge/SDK fixtures pass. They verify conflicts with preserved drafts, reload/reopen, role/conversation guards, unchanged parents and actual Manual `high` versus mapped Adaptive `medium` requests. Native and 640×900 Browser visuals are inspected, including the corrected Native policy contrast. Full source qualification: 637 Node cases (635 pass, two optional memory-engine skips), 116 Browser passes, and 864 Python/Qt cases (827 pass, 37 skips). Staged bundled runtime/Native/loaded Browser/ws/Harness: 58 passes. The root 126-package/native/MIT inventory is unchanged; developer Browser dependencies are excluded from the candidate. The preceding published `56c2ce4` completed all 17 registered hosted checks successfully; fresh matching-head gates remain required.

The complete accepted P0/P1 scope remains binding. Live/virtual adaptive routing and embedded controls, Pi prompt improvement/composition, provenance/indexed history/inspection, live memory, authoritative integration receipts, actual audio, wiki/MCP, plans/jobs/delegation, Home/mobile/multiple windows and full platform/installed/update/rollback/privacy acceptance remain required. Keep DSH and preserved old work available; do not merge/promote or mark the migration complete from this source/staged slice. Earlier checkpoints below are historical.


## October 10 Adaptive Reasoning and Harness settings checkpoint

Tested implementation source: `0d36c3cecad0637169156aead943eb1ba6311f08`, on `feat/augmentor-harness`; qualification recorded 10 October 2026, 16:44 UTC. The subsequent qualification commit changes documentation only.

The active `feat/augmentor-harness` candidate adds the selected public MIT Adaptive Reasoning 0.2.3 pure policy through supported Pi 1.1.0 request/context/tool hooks, per-chat saved Manual/Adaptive effort, exact profile mappings, Harness Reasoning settings and actual requested-versus-saved Context decisions. Neutral defaults have no routes; explicit model selection is preserved and unsupported effort changes are refused. [The owning record](AUGMENTOR-HARNESS.md#adaptive-reasoning-and-effective-thinking-controls) and [selected attribution](../packages/runtime/vendor/adaptive-reasoning/SOURCE.md) record persistence, conflicts, structured-tool exclusions and original MIT notice. Native/Browser layouts and owner installations/configuration remain intact.

Qualification: 636 Node cases (634 pass, two optional memory-engine skips), 116 Browser passes, 864 Python/Qt cases (827 pass, 37 skips), and 57 staged bundled-runtime/ws/loaded-Pi/Harness cases pass. Real SDK/synthetic-provider and rendered Chromium cases verify effective request effort, ephemeral guidance/schema filtering, blocked calls/restored failure-floor tools, settings conflicts, branch/restart and no settings inference/replay. Version/type/build/private-source checks pass; selected policy/license and changed stage bytes match source. Preceding published `5e91cf1` has 20 hosted successes and two still-live Windows native-runtime jobs at recording, no failure; their exact handles are in the owning guide. Fresh matching-head hosted checks remain required.

This is a qualified source/staged slice, not a selected release or migration completion. The complete accepted P0/P1 delivery matrix remains binding, including Native/Browser settings and live/virtual routing, prompt improvement/composition, provenance/indexed history/inspection, live memory, integration receipts, actual voice/audio, wiki/MCP, plans/jobs/delegation, Home/mobile/multiple windows and full platform/installed/update/rollback/privacy acceptance. Keep DSH and preserved old work available. Earlier checkpoints below are historical evidence.


## October 10 Harness shared prompts checkpoint

Current implementation source is `88569bb54d03c0e549101be33fcc0c67310ac86a` on `feat/augmentor-harness`, in [draft PR #45](https://github.com/ManoloRemiddi/augmentor-agent/pull/45). [Shared prompt qualification](AUGMENTOR-HARNESS.md#shared-prompt-library-and-editor) connects the existing Browser picker/editor to the same shared service without another store/loop. Actual Chromium/HTTP/Pi/SQLite and production Native-client evidence covers stable CRUD/rename, revision conflicts with preserved drafts, instructions, reload, two-step Enter, one private clipboard snapshot, pending/no-auto-send and stale-conversation guards. Pi Improve prompt remains explicitly unavailable. Existing Native/Browser layouts and owner state remain intact.

Full checks: **615 Node cases/613 passes/2 opt-in controlled-memory-engine skips**, **864 Python/Qt cases/827 passes/37 platform/dependency/environment skips**, **116 Browser passes**, and **55 staged runtime/owner/Browser/ws/Harness passes**. Source/staged bytes match; no dependency/binary/license inventory changes. The guide records initial log/evicted-response/readiness fixture failures and their fixes, actual narrow editor image and no timeout increase. Preceding head `e154271` has 20 hosted successes and two live Windows native-runtime jobs; older `b5fc588` ARM now has terminal success. Existing handles were inspected without restart. Fresh matching-head hosted gates remain required.

The full accepted P0/P1 scope remains binding. Pi prompt improvement and command/resource/instruction composition, adaptive reasoning/settings/routing, provenance/indexed history/inspection entry points, live Hindsight bank/cutoff/controls, authoritative integration receipts, actual voice/audio, wiki/metafolder/search/MCP, plans/todos/goals/jobs/delegation, Home/embedded/mobile/multiple windows and complete platform/package/installed/update/rollback/privacy acceptance remain. Do not merge/promote, select an installed release, retire DSH or mark the migration complete. Earlier checkpoints below are historical evidence.

## October 10 Native Harness branching and ordinary input checkpoint

Current implementation source is `3100486cc75b3bbfdeacf8935b56b7fa83d7eb17` on `feat/augmentor-harness`, in [draft PR #45](https://github.com/ManoloRemiddi/augmentor-agent/pull/45). [Native Branch/Edit and ordinary input qualification](AUGMENTOR-HARNESS.md#native-branchedit-and-ordinary-sdk-inputs) now drives the production Qt Window/Controller/socket through real message anchors, original-template Edit/Cancel, exact native read context, unchanged parents, saved-child reopening and active-turn refusal with a synthetic provider. It fixes ordinary/FIFO skill/template expansion, records truthful handled inputs, keeps Stop/crash preparation effects unknown without replay and gates Harness input on actual startup/selection readiness. The exported Pi 1.1.0 RPC disposition callback's internal upstream label and upgrade compatibility boundary are documented.

Full checks: **614 Node cases/612 passes/2 opt-in controlled-memory-engine skips**, **864 Python/Qt cases/827 passes/37 platform/dependency/environment skips**, **114 Browser passes**, and **54 distinct staged runtime/owner/Browser/ws/Harness cases**. Actual Qt/Chromium and synthetic provider input establish source/staged behavior, not live Hindsight, physical audio, owner-installed adoption or complete OS parity. The preceding published head `b5fc588` has a terminal Debian Harness first-answer timeout with unproven sole cause; fresh checks are required. Its Windows ARM native-runtime job was still live when re-polled; the guide retains its exact handle and the failed job. No blind restart or timeout increase is used.

Native end-to-end source branching is now qualified. The full migration still requires adaptive reasoning/settings/routing, provenance/indexed history/inspection entry points, Harness shared Prompt Library/editor and command composition, live memory/cutoff/control acceptance, authoritative integration receipts, actual voice/audio, wiki/search/MCP, plans/goals/jobs/delegation, Home/embedded/mobile/multiple windows and complete platform/installed/update/rollback qualification. DSH, owner installs/settings and old dirty/private work remain intact; do not promote or mark the migration complete from this slice. Earlier checkpoints below are historical evidence.

## October 10 Harness Branch/Edit checkpoint

Current implementation source is `508958ad65fbe1b783ceb6600c4a06fd585b263e` on `feat/augmentor-harness`, in [draft PR #45](https://github.com/ManoloRemiddi/augmentor-agent/pull/45). [Harness Branch/Edit qualification](AUGMENTOR-HARNESS.md#harness-branchedit-controls-and-steering-history) records actual local web controls, exact native tool prefixes, steered-input display cutoff, unchanged parents, draft/epoch guards and no inference from preparation/reload. Origin-scoped inherited receipts protect child queue/pending input across Harness/Native/Browser. Existing Browser Branch/Edit buttons now reflect their actual run guard while queue Send remains available. Full source checks: 612 Node cases/610 passes/2 platform skips; 863 Python/Qt cases/826 passes/37 platform skips; 113 Browser passes; 53 staged cases. Actual source/staged Linux Chromium and the 640×900 screenshot pass with synthetic providers, not live Hindsight/provider or physical installed acceptance.

Earlier published head `01535c78ae6065f8ea6e9ce84c98ad97e96743a2` finished with 14 hosted successes, one Debian failure and two downstream skips. The owning record links that job and diagnoses the queue-Send/Branch/Edit readiness race, preserves the initial failed local correction and records the final renderer/test fix. Fresh matching-head hosted gates remain required for this new source. Native end-to-end branching, live memory cutoff, old history, prompt/command controls and every remaining accepted P0/P1 service/adaptive/provenance/platform/installed gate stay open. DSH and owner installations/settings remain intact. Earlier dated checkpoints below are historical evidence; the owning delivery matrix remains the full migration scope.

## October 10 Augmentor Harness candidate

The owner authorized the accepted Pi migration build. Branch `feat/augmentor-harness` starts from main `79784a5687b73234b9524e7a48e91f01306f73c9` in an isolated worktree. [Harness implementation and qualification](AUGMENTOR-HARNESS.md) owns the Pi 1.1.0 candidate, local Chat/Trajectory/Context interface, MIT timeline reuse, observation/privacy/transport contract and outstanding P0/P1 gates. Installed applications, model/speech settings and old dirty work remain intact. Source and fixture evidence do not qualify removing DSH or promoting a release. [Draft PR #45](https://github.com/ManoloRemiddi/augmentor-agent/pull/45) contains the foundation plus supported parsed-provider inspection, declared-capacity/usage and policy display, deterministic Pi tool budgeting, native-original excerpts, idle/cold repair and advisory repeated/error/progress reassessment. The bounded-recovery follow-up at `46519d736145a155dca397e4be17e3a2aba12817` adds per-turn action guards, shared retry limits, durable status notices and startup cancellation. The guide records 558 passing Node cases (2 skips), 822 Python/Qt cases (37 skips), 104 Browser cases and 39 staged runtime cases. Inspection follow-up `42201ce3e8981b1fae6be34388bc21227f77a4c5` binds each request's effective cap to its policy snapshot and keeps execution events at turn scope; its full Node/staged suites pass with the same counts. Queue, adaptive/source-provenance, integration and installed-release gates remain open. At head `2b3caff372954b0f5524ddbb8bdeee5fb3521dc7`, all 17 matching-head hosted gates passed, including Debian, installed/Browser packages and Mac/Windows artifacts. The subsequent durable-queue source slice adds stable receipts, FIFO, Stop/error/cold pause and explicit resume across Harness/Native/Browser, with 571 Node passes (2 skips), 824 Python/Qt passes (37 skips), 106 Browser passes and 45 staged passes. Actual offscreen Qt and Native Messaging Pi bridge fixtures pass; the isolated Harness GUI restores and continues a paused follow-up. That queue-only checkpoint left responsive steering unavailable. Queue implementation is `aa0a6b2ee2f58073c4375c2a75917f4822e4edfe`; qualification head `5e898ce22333298ee1be8ac630f3f38ca140853d` subsequently passed all 17 hosted checks. No installed update or DSH retirement is qualified.

The responsive-steering source `17b7e16aa4d07b64cef05b66eba286ab0a8b90e5` promotes identified corrections within the same Pi AgentSession, cancels only obsolete provider generation, settles dispatched tools and preserves the action ledger. Generation/preparation/payload/tool/Stop/crash fixtures, actual Qt Steer and the scoped Browser bridge pass. The Harness GUI repair prevents notices from duplicating interrupted output after reopen. Full checks at that historical checkpoint: 585 Node passes (2 platform skips), 824 Python/Qt passes (37 skips), 106 Browser passes and 50 staged passes. It accepted literal text and declared SDK input transforms unavailable; the follow-up below supersedes that limitation. Qualification head `216836fb9810f60dea9ec034e56222a3c423136e` has 21 hosted checks passing and one Windows ARM native-runtime job still in progress at this recording, with no failure. These are packaging/source gates, not installed or physical platform acceptance.

SDK input compatibility source `2f40eb7801fa68e995a90c8dcb672efa46c7c9b1` runs public Pi input handlers and approved skills/templates for identified corrections, retains transformed images, rejects registered commands before admission and releases the host state lock during asynchronous preparation. Handled inputs have a truthful terminal receipt/status; Stop/crash/failure keep uncertain processing unknown without replay. Chat/copy/edit and Pi memory retain the original submission separately from prepared native/Context input; real SDK exact branch/edit remains verified. Selected Pi MIT template functions and original staged notice are recorded in [sources](SOURCES.md). Full checks: 597 Node passes (2 platform skips), 825 Python/Qt passes (37 skips), 107 Browser passes and 51 staged passes. Actual SDK, offscreen Qt, scoped Native Messaging bridge and isolated Harness GUI evidence are in [the owning qualification record](AUGMENTOR-HARNESS.md#sdk-input-compatibility-and-original-submissions). Fresh matching-head hosted checks, loaded Pi Browser, representative live providers, full prompt/branch controls, adaptive/source-provenance and service/platform/installed gates remain open. The accepted full P0/P1 scope is unchanged; DSH is retained and no installed selection or owner settings changed.

# Start here: agent handoff

## Windows recovery after a stopped managed service

A one-second local check timed out before Windows could refuse a connection. With four seconds allowed, the stopped service refused the same connection in 2.03 to 2.05 seconds. The existing recovery path can then verify the saved owner and resume it. Timeouts and unknown listeners still block startup. Other platforms retain the previous deadline.

On physical Windows 11 x64 the public preview reproduced the failure. The installer from e3c75974 restored the chat twice from the normal Start menu shortcut after complete managed service shutdowns. The local service was listening by 9.80 and 9.38 seconds. Desktop filtered to the local model and used the previous answer correctly after restart. Three probe tests passed on Windows and macOS. A bound non-listener can time out on Darwin. The Linux recovery, window and catalog selection passed 57 tests. The combined build and a full OS restart require separate qualification.

## Streamed reply display and provider defaults (issue 57)

For a non-text final assistant message Desktop keeps the exact text already streamed. Final text still takes priority. History can recover this text only when chunk events are available. The DSH execution adapter treats unset and null reasoning efforts as the same provider default. Real differences still generate a notice.

Based on 744ca021. Both regressions reproduced before the change. Linux passed 47 Qt and reply checks plus 38 DSH tests with local providers. The offscreen native Desktop reply test also passed with a Mac ARM packaged runtime. No external provider, Windows installer, or session persistence change was qualified by these tests.

## Model picker regression 50

Against 744ca021, grouped catalogs raised a TypeError when scaling a list item. Group headings now take their font scale from the picker. On Linux with PySide6 6.8.2.1 the actual offscreen Desktop preview opened, filtered and selected a fixture model ten times. The 36 window, scale and catalog tests passed. Windows packaging and real provider connections require separate qualification. No installer changed.

## Windows managed runtime diagnostic (related to issue 58)

A separate managed setup path still needs its profile junction. On Windows 11 x64,
the candidate managed module loaded with the 39e69c59 installer reported WinError
448 on both attempts under process-only RedirectionGuard. Normal setup reached
readiness twice and a local model returned the exact requested answer. Existing
DSH fingerprints matched. The diagnostic does not change module resolution.
Removing the junction loses plugins. Checking only its destination still leaves
Node blocked. A physical copy worked in isolation but needs update, integrity,
rollback and removal tests before adoption. Keep the issue open.

## Windows Browser staging under RedirectionGuard (issue 58)

The Windows integration installer binds the staged Browser bundle to the three pinned ESM entries in the selected DSH and application directories. This keeps the original module instances and avoids creating junctions in the plugin. A changed import signature, dependency version or entry point requires review. If the selected installation moves, rerun setup. The product records hashes after binding. Linux and Mac staging are unchanged.

Base e0d93693 reproduced WinError 448 at dsh-tools on Windows 11 x64 with RedirectionGuard enabled for the installer test process. With the change, install, reinstall and native Node plugin loading passed using pinned dependencies and fixture host inventory. Run scripts/windows-browser-staging-proof.py with the Windows payload Python and the payload directory as its argument. This does not cover the separate managed profile junction or prove end-to-end provisioning.

## Browser interaction ownership (issue 56)

When another window holds the conversation, the product endpoint returns HTTP 409 with X-Augmentor-Error set to interaction-owned. Browser explains how to switch conversations or start another chat. The draft stays available, the original owner retains control and no retry occurs. Other errors retain generic handling. Update both the product adapter and Browser host together.

Base 744ca021 returned generic HTTP 400. A local Chromium test exercised the real chat and submit modules against the product handler with a fixture Desktop lease. The draft survived one rejected claim and an explicit claim succeeded after release. Full native messaging and packaged upgrades remain separate checks.

The loaded Pi Chromium follow-up source `346b987283273ee9e59fcc2e8b9f925a46c3ae3f` now drives the actual extension/native host/Pi bridge with an isolated synthetic provider/page. Real snapshot/type/click/screenshot, identified template-expanded steering, Remove, reload, Stop/paused FIFO resume and exact Branch/Edit/unchanged-parent checks pass. It fixes streamed rendering re-disabling queue Send and adds trusted explicit Browser workspace isolation without changing the default. Full Node: 598 passes (2 platform skips, 600 cases); Browser: 108 passes; staged bundled-runtime/ownership/ws/loaded-extension: 52 passes. Native Python/runtime implementation is unchanged; the earlier 825 Python/Qt passes remain scoped evidence. [The owning qualification record](AUGMENTOR-HARNESS.md#loaded-pi-chromium-extension) records visual proof and the fixture interpreter-path repair. This supersedes the earlier loaded-Linux-Pi gap, while live providers, Mac/Windows/other browser and installed acceptance, live memory cutoff and every remaining P0/P1 gate stay open. Previous head `b16ff64be15374b2f284a0223985fe4f66f94cc5` has 12 hosted successes and three packaging jobs still in progress at recording, with no failure; fresh matching-head checks remain required. DSH and owner installations/settings are untouched.

## October 5 dictation repair downloads — live

The owner confirmed the recording overlay and authorized publication. PR #39
is merged; release preparation PR #40 is merged as `a45a4dc821e0e8ca744f81452025c3ddc807898b`.
Linux, Apple-silicon Mac and Windows x64/ARM64 preview 3 all retain source
`3d1e6153f1e3aed86f56d915d60cd1d55ea49190`. Eight exact-source workflows pass; all 35 public
assets pass anonymous full-byte hashing. The live website selects this cohort;
[the October 5 release ledger](HANDY-DOWNLOADS-2026-10-05.md) records sizes, digests,
qualification, deployed website/copy binding and physical acceptance boundaries.
Preserve immutable older assets, the owner’s compatible installed 0.2.11 build and
open conversations. Owner-reported restart restores the compatible installed native component before
a status probe; it reports enabled/ready on Ctrl+Space with no tray/error.
Mac/Windows physical microphone acceptance remains separate from package checks.

## October 5 animated dictation overlay

[The Handy rendering record](HANDY-INTEGRATION.md#october-5-animated-overlay-rendering)
tracks today's WebKitGTK 2.54 update and reproduced missing static pill/border/
cancel elements during animated recording. The Linux orb now invalidates the
whole transparent frame while mounted, preserving the approved visuals and
model/graphics placement. The prior binary fails the new static-frame check; the rebuilt native component
passes nine recording frames plus actual virtual-mic speech/paste/cancel, with
and without legacy rendering flags. Compatible 0.2.11 release `20261005-095559-8aa03c9b` is
selected, and its automatically started dictation component is enabled/ready in
the unchanged Wayland session. Sealed inventories verify and settings remain
unchanged. Login startup is enabled/active; existing Desktop/Mobile chats retain
their earlier running build. At this adoption checkpoint, owner visual/reboot
acceptance and customer publication were pending. The confirmed repair, observed
restart recovery and live preview-3 downloads are recorded above.

## October 5 dictation reboot recovery

[The Handy startup recovery record](HANDY-INTEGRATION.md#october-5-reboot-startup-recovery)
owns the observed saved-on broker without its native component, automatic
restoration/retry, off-state and resource cleanup tests, and compatible installed
adoption. Recovery release `20261005-085541-c8193467` was selected before
the rendering repair above superseded it. Its broker automatically starts Handy and reports ready with
unchanged Ctrl+Space/preferences. Desktop/Mobile chats were not restarted and
retain their earlier build. The precise initial startup exception was not captured. Source and
installed artifacts remain separate; the owner's working DSH/speech, settings
and conversation windows must be preserved. Public preview-2 bytes are unchanged.


## October 4 Codex native launch merge candidate

PR #28 integrates current main and browser/prompt/DSH candidates while preserving
new platform and admission logic. Its 14 launch/deployment cases and seven voice
cases pass with type/build checks. [Codex packaging](CODEX-PACKAGING.md#october-4-native-launch-and-deployment-merge-qualification)
records the corrected test fixture and source boundary. Hosted platform/package
checks remain the merge gate; installed applications are unchanged.

## October 4 DSH compatibility merge candidate

PR #37 combines current main with the browser-typing and saved-prompt fixes.
All 80 DSH 0.2 contracts, 96 Browser and 28 focused native cases pass, as do
type/build checks. [DSH compatibility](DSH-0.2-COMPATIBILITY.md#october-4-integrated-source-merge-qualification)
records scope; hosted platform/package checks remain the merge gate. Public
installer pins and installed applications are unchanged.
The first hosted Linux run found a stale Browser-plugin pnpm lock. Its exact-version
correction, passing frozen install, 516-case locked-DSH Node suite and real SDK
proof are recorded in the compatibility guide; fresh hosted validation is required.

## October 3 DSH 0.2 compatibility

[Compatibility and migration](DSH-0.2-COMPATIBILITY.md) records the dual-version plugin contracts, local history bridge, provider/preset migration and Linux deployment scope. All three installed Linux windows now run the recorded compatible artifact; Doctor diagnostics are clean. npm publication lacks authentication; customer installer locks remain separately qualified.


## October 4 saved-prompt Enter merge candidate

PR #11 integrates the current main and browser-typing candidate without code
conflicts. All 95 Browser and 25 focused native tests pass, with type/build
checks. See [saved prompts](SLASH-COMMANDS.md#october-4-integrated-source-qualification)
for scope; hosted platform/package validation remains the merge gate. This is
source integration and does not change installed selections or running windows.

## October 4 browser typing merge candidate

PR #31 integrates main `d93eb49` while preserving both handoff histories.
Current type/build and all 93 Browser tests pass; hosted package/platform checks
remain the merge gate. See [Desktop control](DESKTOP-CONTROL.md#october-4-source-merge-qualification)
for scope. Installed selections and running applications are unchanged.

## Application SDK alignment source — October 3

The owner-authorized source integration is complete: product PR #34 merged on
main at `602669a`, then SDK PR #2 merged at `3797777`. Both merge trees match
the reviewed candidates. The developer maintenance guide now defines how future
product updates reach the SDK. Fresh packed/runtime, Browser and platform checks pass; see
[the source update record](SDK-ALIGNMENT.md). No release or installed app update
is performed by source integration. Preserve the separate unfinished canonical
settings work and the owner's live applications.
Merged-source validation is complete: six SDK jobs pass at `3797777` and eight
product jobs pass at `602669a` on attempt 2. The initial loaded-Chromium queue
timeout, four passing local runs and remaining experimental acceptance gate are
retained in the alignment guide; the retry does not establish its cause.

[SDK alignment](SDK-ALIGNMENT.md) owns the paired preview 4 candidate, feature
states, shared-settings boundaries, Codex role/tools/session/memory isolation,
platform bootstrap/private files and per-OS startup adapters. Source and fixture
qualification do not deploy the live YouTube/Sponsor apps or certify a fresh
Mac/Windows SDK install. Hosted platform/paired-package checks and installed
acceptance remain distinct. Preserve the owner's dirty canonical checkout and
independent third-app test.

The selection follow-up binds Codex app context to durable operations, enforces
the 16 KB UTF-8 boundary and scopes branch-status recovery to its parent.
DSH retains latest-session context; the capability snapshot reports this
difference. See the alignment guide's exact tests, initial failures and remaining
customer acceptance gates before claiming release readiness.

The workspace settings follow-up integrates the approved thinking-display choice
with profile-specific persistence/cache keys, including same-origin app isolation.
Its 88 Browser and 11 workspace contracts pass locally; hosted package validation
remains separate. The canonical owner's settings/dictation edits are preserved.
Direct Codex profile registration now enforces the same 128-character connection
identifier contract as SDK planning and the pinned host, before registry writes.

Current functional pair: product `8a085be` / SDK `925b72e`. All six SDK jobs,
all three platform contracts, Mac 14/26 bundles and Windows x64/ARM64 desktop
checks pass. Full Linux/package/Browser validation and Windows x64/ARM64
packaged installation also pass. Source/package qualification is complete for
this pair. The alignment guide records exact run URLs, the requirement audit
and four inspected Chromium component
renders. These source checks do not promote a release or migrate an app.

## October 3 Handy publication — historical preview 2

PR #30, icon/session-isolation PR #33 and matched packaging/lifecycle PR #35
are merged. PR #35 squash is `5d4ab848e2d8e1e49a030fa2c139e6b7d65ce009`;
all customer preview-2 packages and tags use exact qualified source
`6f001fd395a4575ea58d1899f7b68aa1d5283004`. Linux, Apple-silicon Mac and
Windows x64/ARM64 releases include native Handy, the themed recording pill
and requested four-pixel orb correction. No separate Handy tray is needed.
All eight final-source workflows pass, including both Windows CPUs' fourteen
installation/repair/restoration/removal stages and strict inventories.

[The published download ledger](HANDY-DOWNLOADS-2026-10-03.md) owns exact
public URLs, checksums, anonymous full-byte verification, source/merge scope,
supplier notices and remaining physical microphone/permission/input acceptance.
[The integration guide](HANDY-INTEGRATION.md) retains historical failures and
fixes. Disabled settings refresh preserves off-state and releases maintenance
leases. Preview-1 assets stay immutable and do not include Handy.

The owner's compatible 0.2.11 installation is separate from these customer
previews. It was not replaced or restarted during publication. The selected
build changed independently during qualification, while the dictation broker
was observed ready from its earlier compatible staged build. Inspect selected
and running identities before any future update, preserve matching DSH/speech
and active conversations, and keep tests off the owner's display/audio session.
Do not infer physical acceptance on every PC from hosted package proofs.

The October 2 Windows preview-1 record below is historical; preview 2 and its
bundled guide supersede the no-Handy delivery scope. Repair only the exact build;
do not overlay preview 2 onto preview 1 or a different product contract.

## Windows 0.2.13 public preview — release record, October 2

Windows support is merged in [PR 20](https://github.com/ManoloRemiddi/augmentor-agent/pull/20),
main merge `9baf711440c104d645494b07758c7c1e8ef125a2`.
[The public preview](https://github.com/ManoloRemiddi/augmentor-agent/releases/tag/v0.2.13-windows-preview.1)
contains native x64/ARM64 installers, SHA256SUMS, a simple guide and per-architecture
package/health reports. Both architectures pass the [public build](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/37064707283)
at exact source `f8afb844e8073e2f36674e8684094d95155a14e2` (the reviewed PR head).
Each complete payload is verified before and after actual public-launcher rendering
with native Windows Qt, readable fonts and 424×484 UI output. Installer packages
use ordinary per-user folders and no compiled development qualification switches.
The public x64 Setup is not installed on the hosted Server build runner, whose
OS is below the advertised Windows 11 25H2 minimum. Earlier development-candidate
installation/recovery evidence remains separately scoped below.


Installer digests verified locally and against GitHub's stored-asset digest:

- x64: 363,568,540 bytes, SHA256 `fef5902c5fd7222fe4f59c2777e5b8ae7bb0cab80d2e5edf736bf75e83d3e7cd`.
- ARM64: 331,549,976 bytes, SHA256 `b5b2c8a79987c44bc4da10b1893bc9459af5797d96deef18fa0e2f7d20867e5d`.

The owner explicitly chooses first physical installation through this public
download and subsequent feedback. No physical Windows, RTX Spark or every-provider
acceptance is claimed. This is unsigned preview delivery, not signed/stable
qualification. Automatic updates, cross-version upgrades, full local voice/memory,
desktop automation and Windows Pi/Codex remain pending; Handy is not bundled.
[The preview guide](WINDOWS-PREVIEW.md) is the current installation/update/removal
contract. Linux/Mac installed applications and their existing release assets have
not been replaced by this Windows publication.


## Windows public preview — October 2, current direction

The owner explicitly authorizes merging and publishing the Windows preview now,
then installing the public download on a physical PC to provide feedback. They do
not have a remotely accessible Windows test machine and waive that prerequisite.
This supersedes the September 28 draft-only/publication restriction below.
[Public installation guide and limits](WINDOWS-PREVIEW.md) own the current delivery
scope. Windows 11 25H2+, native x64/ARM64, unsigned preview, DSH setup/chat and manual
Chromium extension installation. Automatic updates, cross-version manual upgrades,
local voice/memory engines, desktop automation and Windows Pi/Codex are unqualified.
No physical Windows or RTX Spark acceptance is claimed.

Latest completed development evidence at `14f7e57`, merge checkout
`cede6c752b2aed964bf93136e655ea78adee266c`:
[full Windows application](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/36438724509)
and [native installer](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/36438724443)
pass both native CPUs; shared Mac Qt also passes. Downloaded full reports confirm
independent source restoration/completion and actual native UI reopening, with no
inventory differences (x64 65,946 files; ARM64 65,930). These reports concern 0.2.12
development candidates, deterministic provider chat and same-build updates, not
this new public distribution profile, real-provider acceptance or N-to-N+1 updates.
The public build integrates current 0.2.13 main including the Handy shared controls;
the Windows preview does not bundle Handy and avoids starting its unavailable companion.
Delivery uses the reviewed merged source and records fresh native
rendering, sealed inventory and installer digests separately.

### Historical September 28 implementation record


## Windows implementation — active, September 28

The owner authorizes autonomous implementation through the complete Windows app;
physical testing follows when a Windows machine is connected. Work on
`feat/windows` in [draft PR 20](https://github.com/ManoloRemiddi/augmentor-agent/pull/20).
Do not merge, publish customer downloads or deploy personal installations.
Keep one shared product, approved UI and existing model/voice settings. Native
Windows x64 and ARM64 are targets, including NVIDIA RTX Spark N1X; no RTX hardware
qualification is claimed. The app is not complete or ready for customers.

### Current evidence

- [Full e98a142 qualification](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/36432080543)
  passes both CPUs and shared Mac Qt at merge checkout
  `521151e33204421421981be0f1f35742bb1c688b`. Downloaded installed reports confirm
  actual full-payload displacement before authenticated replacement, independent
  installer health rendering the real Windows UI with the pending record preserved,
  installation/browser/login identity, busy-draft refusal, damaged-runtime repair,
  coordinated same-build apply, verified reopening and removal with data retained.
  Inventories have zero differences: x64 65,943 files / 1,266,306,830 bytes; ARM64
  65,927 files / 1,245,008,845 bytes. DSH chat/history uses a deterministic provider.
  This predates source restoration/completion and is not N-to-N+1 or physical acceptance.
- [Fast Windows at 5277087](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/36434815432)
  passes both CPUs, including native UI health, compiled guards and all 62 update
  cases with thirteen distinct-restoration cases. Current active-record pinning
  during completion and the independent observer below postdate this evidence.
- [Inno at 04f3317](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/36433486621)
  passes both CPUs at merge checkout `abf36a2cf01fb7c71b2604ae3e72a53c1d64f617`.
  Downloaded reports confirm standalone exact-source application without installed
  launcher/Python/metadata, source lookup despite changed selection, busy/wrong-source
  refusals, old payload preservation, restored repair metadata and synthetic health
  with the original update unchanged. These exact-template tests use real private
  Python/native bootstrap and inert other components; they do not render Qt.
  [Inno at 5277087](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/36434815332)
  also passes both CPUs. New extracted observer execution remains pending.

- Full `5277087` x64 source restoration/completion now passes in
  [36434815454](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/36434815454),
  merge checkout `c57a5c7492cf0f338e8e59df7f11a07b9e0fdb9e`. Downloaded evidence confirms
  actual standalone source installation, exact original archival, distinct outcome,
  real Windows UI health and reopening. ARM64 is still running. This revision uses
  fixture orchestration and predates the extracted product observer at `9005784`.
- [Fast Windows at 9005784](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/36437964535)
  passes both CPUs, including health-time active-record pinning. Its native installer
  observer and full application workflows are running/pending; no observer pass is claimed.

### Implemented contracts and current work

The retained original installer and its durable private selection identify the
exact source bytes. Registered repair needs no installed executable/runtime and
refuses unresolved updates or a foreign source. These raw receipts are not
publisher trust or proof of health. Separate signed-bundle verification supports
an exact recorded recovery artifact after delivery expiry; no customer key/feed
or updater UI is enabled.

Ordinary native desktop/browser startup blocks an unresolved journal before Python
loads. A fixed health action renders the shared UI in a temporary private profile
without conversations or companion startup; an independent observer checks its
release identity and owned process exit. Full payload verification and health are
required before journal completion. Confirmed live reversible preparation can
archive cancellation before any shutdown; uncertain cleanup/write/APPLY retains
its unresolved record. See [lifecycle](LIFECYCLE.md#confirmed-cancellation-before-shutdown).

Windows staging seals every packaged file/directory into an inventory bound by
release metadata. Intake refuses changed stages rather than resealing. The shared
inspector accepts independently supplied metadata, allowing missing/corrupt installed
metadata to be detected. Windows uses full no-follow stat and explicit birth time
across path/handle APIs; handle-to-handle change time remains checked. See
[payload inspection](WINDOWS-UPDATE-DELIVERY.md#exact-installed-payload-inspection).

The [independent installer inspector](WINDOWS-INSTALLER-DECISION.md#independent-installer-inspection-before-recovery)
extracts its own Python/shared inspector into fresh protected scratch, checks its
compiled release digest and runs a bounded read-only worker under native exclusive
maintenance admission. It reports counts without clearing a journal, applying,
selecting or repairing a build. Recovery files are packed first in extraction
order. The full app proof additionally checks inspection refusal while a real
window holds an unsent draft; that assertion passes both CPUs at `4412deb`.

New source adds [independent recorded-source assessment](WINDOWS-INSTALLER-DECISION.md#independent-recorded-source-assessment).
The native helper holds a live journal-writer lock and pins the private active
record; its extracted worker matches actual installer bytes and embedded metadata
to the exact recorded source. It reports identity/remaining observation only,
never apply authority. Both native CPUs now pass source assessment and absent-root
inspection/repair at `3b3f89f`; the preceding corruption-fixture failure is corrected.

Exact recorded-source cache lookup now passes both native CPUs at `68062de`,
including a replaced selection naming a synthetic future target. It pins only the
journal's previous installer and still requires independent embedded-metadata
comparison; lookup is neither publisher trust nor recovery apply.

New source adds `/augmentorinspect=health`: the standalone installer retains the
journal writer and active-record pin while exchanging exclusive admission for
read admission. Its independent worker requires a complete source inventory,
launches only the fixed isolated health action, validates exact metadata/native
UI evidence and observes the entire owned Job. Normal startup remains blocked
and no journal is cleared. Five portable health-report cases, 49 update cases
(one local Windows skip), six source-assessment cases, four package cases and
Inno script compilation pass. Native template tests now require damaged-source
refusal, preserved state after failed synthetic health, held kernel admission
and ordinary-startup refusal. Both native templates now pass these cases at
`b6b2313`. Full independent UI health now passes both CPUs at `c530fda`;
synthetic template health remains separate from that actual rendering evidence.

Current work adds [clean authenticated payload placement](WINDOWS-INSTALLER-DECISION.md#clean-payload-placement-before-authenticated-apply).
After actual coordinator exit and final installation admission, Setup pins the
original journal, saves its exact bytes and a fresh placement intent, then moves
any old `current` tree into an owned recovery attempt before copying new files.
A locked tree refuses without deleting files or terminating processes. Unknown
old files remain in the displaced tree rather than the new executable search
path. Missing `current` is permitted only for the registered owned installation.
A prepared receipt follows the move; the original journal remains unresolved.
Manual exact-build repair is unchanged. Local package/update checks and Inno
script compilation pass. Both native templates now pass at `e98a142` in
[36432080462](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/36432080462),
merge checkout `521151e33204421421981be0f1f35742bb1c688b`; downloaded reports
confirm locked-tree preservation, clean replacement and missing-payload cases.
Full placement now passes both CPUs in `36432080543`, with each real displaced
payload preserved and complete inventory/independent UI health verified.

New source adds [independent previous-source application](WINDOWS-INSTALLER-DECISION.md#independent-previous-source-application).
The standalone installer explicitly verifies its exact recorded source under fresh
exclusive maintenance, keeps the same writer/record pins, and performs clean
source installation while preserving the unresolved original journal. It restores
its installer/repair metadata and source selection as well as the app payload.
Ordinary launch remains blocked. Native template/full tests now exercise missing
installed launcher/runtime, changed selection, refusal and independent health;
both native templates pass at `04f3317` in
[36433486621](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/36433486621),
merge checkout `abf36a2cf01fb7c71b2604ae3e72a53c1d64f617`. Downloaded evidence from both CPUs
confirms the source-application stage, followed by independent synthetic health.
Full source application and actual cross-version qualification remain pending.

New source adds the [distinct durable restoration outcome](WINDOWS-INSTALLER-DECISION.md#distinct-durable-restoration-outcome).
A separate live attempt records fresh apply intent and observed installer exit,
then requires source registration/selection, full inventory and local health under
read admission before writing `source-restored` and archiving the original bytes
unchanged. Thirteen new portable fault/storage tests and all 62 update cases pass
locally (one Windows-only skip). The full proof now composes this shared journal
with actual source installation and native health, then reopens; native execution
is pending. Its proposed target is synthetic, not a second packaged version.
The new [independent recovery observer](WINDOWS-INSTALLER-DECISION.md#independent-recovery-observer)
now composes source restoration and completion through the retained installer's
private runtime, including when installed Python is missing. It creates a fresh
attempt, launches a separately owned source installer, observes its actual exit,
then verifies source registrations, selection, helper hash, full inventory and UI
health before unchanged archival. The active record stays pinned during health.
The exact-template and full-app proofs now invoke this product action directly;
template health is synthetic, while the full proof requires actual rendering and
reopening. Local update/package checks and Inno script compilation pass. Fast Windows at
`9005784` passes both CPUs with health-time record pinning. Native observer and
crash-resume qualification remain pending. Additional Inno fault cases now require
real Setup to escape an explicit observer Job and survive its normal exit/crash,
while an ordinary observer child terminates. These cases use production breakaway
without the hosted fallback; Python compilation passes and native execution is pending.

Next: qualify independent observer/source completion, then finish crash-resume
outcome inspection, bounded disk/retention policy, actual N-to-N+1
and customer notification/update wiring. Preserving a displaced tree alone is not
power-loss recovery. Cache artifacts and displaced payloads still survive ordinary
removal. Never infer a healthy rollback source from the selection pointer or clear
a pending journal manually to bypass recovery.

Continue the [feature ledger](FEATURE-MATRIX.md#windows-development-target--september-28):
Windows desktop control, speech/memory provisioning, Home/Pi parity, real selected
Chromium/extension compatibility, ordinary-user Windows and physical input/audio/
graphics/live-provider acceptance remain required. Shared Resonant Voice is 0.1.19
from qualified source `7d0fd6d`, in separate [draft PR 2](https://github.com/ManoloRemiddi/resonant-voice/pull/2).
Personal models, voice placement and installations remain untouched.

Read [implementation status](WINDOWS-IMPLEMENTATION-STATUS.md),
[installer decision](WINDOWS-INSTALLER-DECISION.md), [delivery](WINDOWS-UPDATE-DELIVERY.md)
and [the plan](WINDOWS-IMPLEMENTATION-PLAN.md). Superseded evidence and failure
checkpoints remain in the [historical archive](WINDOWS-IMPLEMENTATION-CHECKPOINTS-2026-09-28.md).

## September 27 Windows implementation plan — historical planning checkpoint

The owner requested a detailed plan before coding. Read the
[Windows implementation plan](WINDOWS-IMPLEMENTATION-PLAN.md) and its
[corrected research](WINDOWS-RTX-SPARK-RESEARCH.md). The targets are Windows x64
and native ARM64, explicitly including **NVIDIA RTX Spark N1X on Windows**.
Retain one shared Augmentor product across Linux, macOS and Windows. The plan
specifies work packages W0–W10, installer/runtime proof, platform adapters,
browser setup, safe coordinated updates and evidence gates. No product code,
Windows build, CI configuration, installation or release changed in this planning
work. Implementation awaits the next instruction to build; start with W0 and W1,
then follow their exit criteria. The existing Mac activation checkpoint below
remains separate and unchanged.
## October 2 embedded Handy candidate

The owner has now accepted the installed Linux dictation through real use and
authorized PR #30's merge after successful checks. The merge review fixes an
existing Codex cancellation fixture to wait for actual provider request receipt
within a bounded deadline, preserving all cancellation/fencing/no-replay
assertions. Await that follow-up's hosted checks before merging; no new installed
cutover is needed. See [the owning guide](HANDY-INTEGRATION.md).

Current implementation qualification: source `81a2bba` passes all hosted native
component jobs (Linux x64, Mac ARM64, Windows x64), shared SDK/application checks,
Debian build and clean installation/update/rollback/removal, actual packaged
Chromium acceptance, and both macOS 14/26 signed development product jobs.
[Validation](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/37036303734)
and [Mac product qualification](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/37036303739)
record the exact completed runs. The owner's Linux installation is enabled and
ready, with Desktop/Mobile online and the standalone tray/startup retired.
Full Windows installer convergence with PR #20, Developer ID/notarization and
physical OS/microphone/compositor acceptance remain customer-release gates.


`feat/handy-integration` starts from public main `d91c520` and implements the
owner-approved system-wide dictation and themed Handy overlay. Read
[the implementation guide](HANDY-INTEGRATION.md) for supplier pins, settings,
microphone ownership, OS adapters, packaging, reproducible proofs and explicit
qualification boundaries. The canonical dirty checkout and existing installed
settings work are preserved. Feature source `c8f67a3` now has an installed Linux
adoption: selected/running build `20261002-141437-663e6383`, artifact
`a47433db434bf446d8001c18182d85b8318c0e78f92fd72f14f8131f75cfd308`, compatible
installed 0.2.11 contracts retained. Standalone Handy startup/process ownership
was reversibly retired and embedded Ctrl+Space dictation enabled on CPU with the
owner's actual palette. [The adoption record](HANDY-INTEGRATION.md#owners-installed-adoption--2-october-2026)
separates that Linux evidence from open hosted lifecycle/platform package gates.
Follow-up source `f60148b` verifies patch application in a separate build Git root
and fences delayed microphone admission. Current selected/running adoption is
`20261002-160803-407ce464`, artifact
`ac681aadeea466f7ce280f5641e8c89ba01e216a299702de3f1de134886240b9`;
both idle windows adopted through acknowledged maintenance. The original cutover
above remains historical evidence. Source `85034ac` includes native admission
expiry and the short Unix socket path. All 615 native cases pass (3 expected skips),
both clean-source Debian packages build and their extracted component passes
actual lifecycle/theme/ownership/EOF proof. Hosted platform results are recorded
in the owning guide as they qualify.
Final feature source `c40e53b` passes 617 shared native cases (3 expected skips)
and a fresh-user clean Debian install/component/shortcut/uninstall proof.
CI follow-up `0e7a19a` prepares reviewed source before restoring compiler files;
Windows checksum-pinned notices retain exact bytes under automatic conversion.
The current installed Linux root above stays enabled and ready; Mac-only
permission/package refinements do not require another Linux cutover.
At `0e7a19a`, macOS 14/26 signed Desktop/Browser development product jobs
pass, including actual copied-helper proofs. The Windows notice-only follow-up
preserves the original missing clipboard dependency license and passes the full
target-filtered notice audit. Final hosted results are recorded in the guide.
Do not claim a qualified Windows installer or physical microphone acceptance
solely from a native build or successful component enable.

## October 2 browser and computer capability correction

[Desktop control](DESKTOP-CONTROL.md#october-2-browser-capability-discovery-and-input-dispatch)
records task ownership/capability discovery guidance and framework-managed browser
input dispatch. Five input regressions, all 70 Browser cases, nine related
capability/policy cases, six DSH composition checks, all 480 root cases (478 passed, two opt-in skips), and type/build checks pass.
Real-browser React input/textarea saved-state verification passed. This does not
establish every application's GUI support or live Google Forms acceptance.
Existing desktop consent, Stop, platform limits and document-target checks remain.
Installed adoption must preserve compatible artifact versions and saved identity
snapshots; the guide distinguishes extension reload from source publication.
Implementation `dffa45c` is pushed in PR #31; the compatible installed Linux
release is selected and DSH guidance reloaded with idle/readiness checks.
Primary retains its draft and original UI process; extension file replacement
is complete but loaded-worker reload remains pending. See the installed checkpoint.



## October 2: installed Codex development option

The owner-authorized Linux update is selected and running in the primary and
mobile surfaces: release `20261002-004606-8f44c801`, compatible product 0.2.11,
artifact SHA-256 `3e89dedc3d701fe66a41bfd0b7ff2558d0aaeb70b76750a9409eac7b0fbf30be`. Both report online/model-ready, voice
controls available, no session restoration error and no pending update. Secondary
is absent. Six saved native settings/conversation-selection files remain byte
identical to their protected rollback copies. No DSH, memory, speech or model
service was restarted; Qwen/Breeze placement and model settings remain unchanged.

This is an incremental private desktop candidate over artifact
`9a68b2442a998e0d0bffafc4c37ec8c1a54aa7b712c53c15dfabf664d4157d08`,
with the reviewed Codex integration through `8796d2b` and deployment corrections
`aa63d5b`, `d800690` and `dfa0922`. It preserves organized native Settings,
submission progress, matching DSH integration and existing speech dependencies.
It is not the complete public 0.2.13 artifact or a new public binary release.
The prior selection remains available through `augmentor-update rollback`.

Codex CLI 0.159.2 is installed in the documented per-user prerequisite location.
A separate desktop Python environment supplies keyring 25.6.0 and retains access
to existing native dependencies; the speech service environment is unchanged.
Detached Codex receives this interpreter. Candidate checks pass: 265 Codex cases
(two opt-in real-engine cases skipped), 53 focused native cases and 14 deployment/
startup cases, plus a real external-CLI synthetic response/reopen proof, actual
native entrypoint rendering and an isolated native Codex setup using the selected
interpreter. Browser bridge/loaded Chromium fixture checks pass; the owner's
installed Browser extension has not been reloaded or qualified by this update.

The first candidate activation failed because a synthetic proof metadata file
incorrectly marked this developer artifact as a fully installed distro package.
The package-version guard refused startup; the working selection was restored
before correction. The replacement preserves the original developer-artifact
lifecycle and now checks the real native lifecycle during promotion. No guard is
disabled and neither immutable artifact was edited in place.

To use the development option, open Settings → Connections → Agent engine →
Codex, then configure a compatible model. The existing DSH selection is retained.
No owner model request was made for qualification. ChatGPT subscription login is
still disabled. The owner's session has no active Secret Service and their wallet
is disabled, so saving API credentials requires an explicitly chosen secure-store
setup. The local Qwen formatter fix and idle model-service restart also remain
separate pending choices. This update qualifies the installed harness option,
not a live owner-provider conversation or physical Codex speech acceptance.

## October 2: Codex Linux deployment preparation

The merged Codex integration requires an external, version-checked Codex CLI
0.159.2 and an interpreter with the protected OS credential-store dependency.
Detached native Codex startup now passes the running native interpreter to its
credential helper, rather than falling back to system Python. Desktop staging
retains and inventories `distribution-prerequisites.json`.

Explicit native `--harness codex` selection now reaches the selected engine,
and future maintenance refuses unsent drafts. Focused startup and promotion tests
pass (14 cases). Preflight now takes the same package lifecycle lease as the native entrypoint.
The first local candidate was rolled back after a proof-only packaging marker
triggered the installed package version guard. The corrected candidate retains
the existing developer-artifact lifecycle; no package guard is disabled. Real
entrypoint, isolated Codex setup and subsequent activation evidence are recorded
separately below.
The owner's compatible 0.2.11 installation requires an incremental candidate that
preserves its DSH product identity and existing native improvements; replacing it
with the complete public 0.2.13 artifact is not a compatible update. ChatGPT plan
login remains disabled, and the local Qwen template change is a separate pending
model-service operation. No model-service restart is part of this desktop update.

## October 1 merge blockers: current main and separate Codex prerequisite

The feature branch integrates canonical main `8c3be5a` at merge `338dbc5`.
Browser observations retain both current main's paging/explicit-read behavior
and Codex's document-epoch action ownership; both documentation/test histories
are preserved. Product versions follow main's 0.2.13.

[Codex packaging](CODEX-PACKAGING.md#separately-installed-runtime--october-1)
now excludes supplier Codex files from production staging on Linux and Mac.
The exact 0.159.2 dependency remains for source tests; products use an explicitly
installed, version-checked CLI in a separate location. Native unknown-file
rejection stays enabled. Bundled supplier redistribution review is incomplete,
not bypassed. Local type/build, 480 Node cases (478 pass, two opt-in memory proof
skips), 65 Browser cases and 598 native cases (596 pass, two Mac-only skips) pass.
The actual production stage collects 229 npm notices, contains no Codex package,
and records the external prerequisite. The real isolated external app-server
startup passes. Final GitHub package evidence follows after qualification.
Source `84beebca01d5f9ee997a2d1ab14f1e50d0dda9f6` also builds both Debian packages
locally from a clean tree and passes artifact hashes/private-state/native notices
review. Its extracted real runtime, using packaged Node, completes one synthetic
Responses request through the default external prerequisite location and reopens
the exact native thread/history without another request. The followup reusable
proof runs at the real Debian and Mac Desktop/Browser packaging boundaries in CI.
The first Linux CI for `84beebc` exposed a loaded-Chromium proof timing race:
the memory status/label changes while its button remains disabled until context
loading finishes. The proof now waits for the requested button to become enabled
before clicking once; it does not retry the configuration action or skip the
pause/resume assertions. This changes test synchronization, not memory behavior.
No installed app, source from private dependencies, original canonical working
files, user login cache or live model/speech configuration changed. Subscription
eligibility gates and full C0–C9 acceptance remain open.

## October 1 model-catalog platform qualification

Source `3ca4778b1a6b4e368dd1e82e106a10c29cdea504` passes Mac 14/26 CI,
including all six actual Keychain account lifecycle proofs through the build,
packaged Desktop and standalone Browser interpreters. Linux type/build and
462 root, 65 Browser and 590 native cases pass, with the four documented opt-in/
Mac-only skips; isolated actual Linux protected storage passes again. Linux CI
passes application/Home/credential/source/npm/extension checks and still fails
only at the known native Codex executable notice gate. See
[exact account-model source and CI](CODEX-ACCOUNTS.md#published-account-model-source-and-platform-checkpoint).

All 30 original canonical working files remain byte-identical to their private
backups. No installed app, global auth cache, private speech or approved model
placement changed. A short OpenAI eligibility request is prepared in the account
guide for owner review; it was not submitted. The owner was asked whether OpenAI
has already approved Augmentor's subscription use. Keep production gates false
without confirmed eligibility, and retain the separate pending Qwen activation
question. Native managed auth, live acceptance, notices and the complete C0–C9
plan remain open; do not mark the full integration complete. These followups are
documentation only.

## October 1 current account model catalog

[Current account models](CODEX-ACCOUNTS.md#current-account-model-choices--october-1)
now load through the same host and both existing setup forms. The fixed OpenAI
GET uses only the selected account's protected bearer; no bundled catalog,
inference, redirects, retries or fallback. Visible names/IDs preserve server
order. Bounded parsing, logout/revision/cancellation fencing and both surface
contracts pass with synthetic responses. A choice edits a draft and needs a
completed connection check. Production SIWC eligibility stays false.

The actual pinned native auth schema was also inspected: external
`chatgptAuthTokens` is internal-only and is not used. Native managed auth still
needs its separate eligible, keyring-only, serialized account authority and
thread-state design; it cannot bypass commercial restrictions. Continue the
complete C0–C9 plan. Local Qwen activation awaits owner direction, native package
notices remain a gate, and no installed app/private speech/model placement changed.

The preceding renewal source `57ba17d` passes Mac 14/26 CI and all six actual
Keychain account proofs; Linux application/Home/source/credential/extension
checks pass with only the known Debian native executable notice failure. This
platform evidence is for that exact source; model-catalog source is newer.

## October 1 account-bound profiles and credential renewal

[Bound account/model connections](CODEX-ACCOUNTS.md#bound-connections-and-worker-renewal--october-1)
now separate profile configuration revisions from protected-account token
revisions. Desktop and Browser save the chosen consented account without API-key
fields; changing the default account cannot redirect existing connections.
Every queued root turn checks its saved binding and authoritative native idleness
before durable dispatch. Token changes retire the owned process and initialize/
resume the same native thread. Stop, unknown outcomes and failed resume preserve
unsent work without replay or billing fallback. The transport observer stays
attached and ignores retired child output.

Full local source/UI suites pass; scripted subscription protocol tests and the
actual pinned Codex/loopback synthetic API provider renewal proof pass. The latter
proves new-bearer transport and exact native history, not real SIWC inference.
Final publishing/CI source identity follows in the account guide. Production
SIWC remains source-disabled; the native managed account route, eligibility,
models/limits, live subscription/provider qualification, native executable notice
review and full C0–C9 acceptance remain open. Installed apps, original canonical
work and approved speech/GPU/model placement remain unchanged. Qwen formatter
activation still awaits owner direction. Continue the complete plan.

## October 1 shared ChatGPT host and setup controls

[The account guide](CODEX-ACCOUNTS.md) now covers one lazy host-owned login
controller, provisional issued-client recovery, shared status/cancellation,
explicit plan consent and logout. Existing Desktop/Browser forms use the same
host RPC. Closing cancels only the form's owned attempt, including late start
replies. Cancelled native-store writes cannot activate new credentials; completed
durable activation cannot be falsely reported cancelled. Account changes freeze
admission and release only verified-idle workers; active/unknown work refuses them.
Logout receipts replace stale successful-login text across surfaces.

Build/type, 71 focused account cases, the full 428-case Node suite (426 pass,
two opt-in Docker memory proofs skipped), 61 Browser tests and 586 native tests
(584 pass, two Mac-only skips) pass on Linux with the existing isolated Qt
environment. Actual native-adapter/Browser-bridge IPC tests pass with synthetic
grants; real isolated Secret Service save/rotation/restart/logout/cleanup passes
again. The private-source boundary passes. Published implementation source is
`95229aaf0dfc979b895fb0ef06ed131aaf84c550`.
[Mac CI](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/36866967195)
passes on Mac 14/26, including the new account/controller/native setup tests and
all six actual Keychain proofs through build, packaged Desktop and standalone
Browser interpreters. These use synthetic grants/renewal, not live OpenAI consent.
[Linux CI](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/36866967360)
passes source boundary, Home, application/UI/credential checks, production
dependency notices and extension packaging. Debian packaging still fails only at
the known unreviewed native Codex executable gate; installed-package jobs skip.
All 30 original dirty canonical files again match their private backup bytes.
The following evidence/next-contract documentation update changes no code.

Historical host-controls checkpoint, superseded for account/model binding and
worker renewal by the section above. Production login stays disabled pending
eligibility, with no RPC/environment bypass. The Codex-managed subscription
route, live consent/inference and full C0–C9 acceptance remain open.
Installed apps, the canonical checkout's unrelated work, private speech and
approved model/GPU placement remain untouched. Qwen activation/restart still
awaits the owner's answer. Continue the full plan.

## October 1 protected ChatGPT account primitives

[Account implementation and remaining integration](CODEX-ACCOUNTS.md) now covers
actual cryptographic/loopback OAuth transactions, issued-client reuse, identity
and scope validation, protected account mappings, serialized rotating-token
persistence, interrupted-refresh fencing and bounded revocation/local logout.
Identity-only consent does not enable inference; network-uncertain rotations
quarantine old tokens without replay. The actual isolated Linux native-store proof
passes account save/rotate/reopen/logout/cleanup, with synthetic OAuth/renewal.
Build/type, 55 focused cases, six license-inventory tests and the complete 412-case
Node suite pass (410 pass, two opt-in Docker memory proofs skipped). The default
system Python lacked QtTest; the passing suite used the existing isolated Qt
test environment. No installed dependencies or apps were altered.
`jose` 6.2.12 is locked, and its real MIT notice passes the inventory collector.

Historical primitive checkpoint, superseded for host/UI wiring by the section
above. These classes remained internal and production login defaulted off: no host/profile,
Desktop/Browser or worker-renewal wiring, real account consent/inference,
distribution eligibility or C4/full C0–C9 completion is claimed. Existing Mac CI
passes the expanded account-store proof on Mac 14/26 for source `91db7aa` through
the build, packaged Desktop and standalone Browser interpreters; see
[Mac CI](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/36861022280).
[Debian CI](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/36861022467)
passes application/Browser/credential/npm-notice/Home checks and still stops at
the unreviewed native Codex executable gate. All 30 original dirty canonical
working files remain byte-identical to their private backups. Continue wiring and the
remaining full plan. The separate Qwen activation/restart decision is pending;
do not change its approved formatting/model deployment without owner direction.

## October 1 owner-authorized private-source cleanup

The owner explicitly approved preserving all work privately and removing the
speech-source archive from public GitHub history. See
[cleanup and current evidence](CODEX-SOURCE-CLEANUP.md). A verified private Git
bundle and working-file backups preserve the integration and unrelated native
changes. The approved rewrite is now public at `8e418a0`; current branch/PR
archive requests return 404, but the old cached introduction commit still serves
it. The owner-approved private Support request has been submitted; cached-copy
removal awaits GitHub's review. At `1281935`, source-boundary/Home and both Mac
jobs pass; Debian still stops at the existing native Codex notice gate.
Public voice tests now use an independently authored scripted peer;
real-service source qualification is historical and must not be claimed for the
replacement. No installed app, production speech, owner settings or GPU/model
placement changed. Continue Codex C0–C9 after cleanup; do not reintroduce private
source from old refs, local backups, sibling repositories or npm caches.

## October 1 native V8 sources and original notice collection

[Native source collection](CODEX-PACKAGING.md#october-1-native-source-collection-and-v8-inputs)
now verifies 28 public archives and retains 3,817 original notices plus 25 pinned
source/build files. Eleven additional sources trace the embedded V8 dependencies;
the module lock selects Abseil 20250814.1, and its registry metadata/hash are
verified before fetching the archive. Two full native reports are byte-identical.
Contained aliases have their original targets retained; no filesystem links are
created and no downloaded source code is executed. Three focused native-source tests pass.
The compact committed inventory is reproducible from the collector. Native linked
coverage, unresolved crate/generated-source notices and actual packaging remain
release gates. `2641227` passed both Mac jobs and Debian application/credential/Home
checks, with the same Debian native Codex notice failure. Installed apps, private
speech, credentials and GPU/model settings remain unchanged; Qwen activation still
awaits the owner's answer. Continue full C0–C9, not a narrowed chat-only milestone.

## October 1 native store platform results and packaging source identity

`0726234` passed both Mac 14/26 jobs, including actual Keychain roundtrip/update/
isolation/removal/cleanup through build, packaged Desktop and standalone Browser
companion interpreters. Package inventory/signature checks pass. Debian credential,
application and Home checks pass; its Codex native notice gate still blocks
packaging. See [credential evidence](CODEX-CREDENTIALS.md).

[Packaging source identity](CODEX-PACKAGING.md#october-1-version-and-source-identity-evidence)
now verifies supplementary notices against actual archive bytes and compares
version/commit/path plus all published Rust files. All 128 identity records match
version/VCS metadata; 109 match Rust source completely and 19 retain explicit
source gaps. Two added candidates reduce missing candidate attribution to 20 of
138 archives. Eight focused tests and actual full collection pass; no release
clearance or installer-gate bypass. Installed apps, owner settings and private
speech are untouched. Qwen activation still awaits the owner's answer; continue
remaining C0–C9 work without silently changing its formatter/service.

## October 1 native credential dependencies and actual Linux proof

[Secure credential correction](CODEX-CREDENTIALS.md) supplies the missing native
Python store dependencies for future Debian/Mac packages. Five hashed Mac wheels
have verified notices and complete target dependency edges. A real isolated
Secret Service proof passes through actual Node/helper processes on the pinned
Debian image, covering update/isolation/removal and cleanup. Unit and Mac package
inventory checks pass. Mac build/bundle Keychain proofs are required in CI but
remain pending, including the separate Browser companion without Qt. Owner
credentials/settings and installed apps are untouched.
The Qwen formatter/restart question is pending; do not apply the candidate without
the owner's answer. Continue independent C0–C9 work while waiting.

## October 1 real local-provider diagnosis and unactivated candidate

[Current local Qwen blocker](CODEX-LOCAL-QWEN.md) is now traced to multiple system
messages after llama.cpp maps Codex developer instructions. A fresh real pinned
Codex tool check fails once with HTTP 400, without model replay or owner data.
The separate candidate helper preserves later system/developer text instead of
dropping it. Actual offline tools reproduce original rejection, render both
leading/later developer messages with the candidate, keep single-system output
byte-identical and retain system-image rejection. Guard checks pass. No service
was changed or restarted; owner direction is required to change approved model
formatting. After authorization, qualify real tools/stream/Stop/resume and DSH/Pi
regressions, restoring the original formatter on failure. Continue full C0–C9.
`70935e8` passed both Mac jobs and Debian application/Home checks; Debian packaging
retains the unreviewed Codex native executable notice gate.

## October 1 complete Codex-controlled memory pipeline

[Complete scoped stage proof](CODEX-INTEGRATION.md#complete-scoped-memory-stages-through-actual-codex-activity)
now executes all six actual pinned Hindsight retain/consolidate/page stages during
a Codex Browser I/O window. Both banks cache observations and generated pages;
a page-only marker reaches the next native request. Startup/idle/restart cause
no extra inference, and the complete job receipt/remaining budget survive restart.
All seven focused real-host/companion cases and all 357 root Node tests pass
with both Docker proofs enabled. Replies are synthetic; live classification/page
quality and full C0–C9 remain open. The implementation checkpoint is `7dad3f2`.
`f4f8d87` passed both Mac jobs and Debian application/Home checks; Debian
packaging still stops at the unreviewed Codex executable notice gate. No installed
app/settings, private speech source or model placement changed.

## October 1 Unicode capture integrity and platform checkpoint

[Unicode source integrity](CODEX-INTEGRATION.md#original-memory-text-across-unicode-storage-boundaries)
now preserves emoji across shared memory chunk boundaries. An actual pinned
Codex/real companion proof reproduced SQLite rejection of split surrogate pairs
and verifies exact source reconstruction plus restart dedupe after the fix.
Build/type and all 356 root Node tests pass with real-engine opt-in, including
actual DSH/Pi regression contracts. `4ac6a54` passed both Mac jobs, Debian
application/native/Chromium checks and Home. Debian packaging still stops at the
unreviewed Codex native executable notice gate. Continue full C0–C9; complete
memory stages/quality, live providers, eligible subscription login and release
qualification remain open. No installed app or private speech source changed.

## October 1 Codex memory source activation and both interfaces

[Launcher and UI qualification](CODEX-INTEGRATION.md#codex-memory-launcher-and-existing-interface-controls)
now enables the shared memory client in the development launcher. Actual Qt
Enter/Send and Memory dialog tests use that launcher, pinned Codex and isolated
real companions. Loaded Chromium verifies continuity, exact branch/edit capture
and existing Memory settings pause/resume. Browser's missing memory RPC route is
connected; both adapters report host-owned capability. Old chats retain their
recorded contract; new chats receive memory tools. Build/type, all 355 root Node
tests (real engine opt-in enabled), 56 Browser tests and 570 native tests (568 pass,
two Mac-only skips) pass on Linux. Window lifecycle assertions also pass after
replacing the Mac CI fixed animation sleep with a bounded completion wait.
`cec1fe4` CI exposed an asynchronous recovery-export race and that Mac 26 timing
failure; both are corrected in source. Await fresh Mac/Debian CI before claiming
platform parity. Full C0–C9, memory quality/complete stage qualification and
distribution gates remain. No installed app, private speech source or inference
configuration changed.

## October 1 Codex controlled-engine cancellation

[Actual controlled-engine proof](CODEX-INTEGRATION.md#actual-codex-controlled-memory-window-and-cancellation)
joins pinned Codex, the real Python companion/gateway and a disposable pinned
Hindsight 0.10.0 container with synthetic inference. Browser tool activity admits
one generation; Stop closes its upstream socket, stops the job and grants no idle
or restart replay. The proof corrected `browser_tabs` to the actual registered
`browser_tabs_list` in memory's spare-compute allowlist. Build/type and all 354
root Node tests pass on Linux with the opt-in Docker proof enabled. Default CI
skips that one Docker case; no model-quality or completed memory-stage claim.
Continue loaded native/Browser memory proofs and launcher activation, then full
C0–C9 requirements. Installed apps, settings and private speech remain untouched.

## October 1 actual Codex host and memory-companion qualification

[Pinned host/companion evidence](CODEX-INTEGRATION.md#actual-pinned-host-and-memory-companion-qualification)
now covers scoped source reads, voice/text provenance, historical child capture,
capture pause across restart, pre-turn Stop and outage/backfill without replay.
It found and fixed native rejection of mixed dynamic-tool registration formats;
memory tools now use the same canonical function format as Browser/Home.
Build/type, 353 root Node, 56 Browser and eight memory-budget tests pass on Linux.
The actual Codex and Python companions use isolated state and synthetic inference;
this does not certify real controlled-engine generation or memory quality.
Continue controlled inference/gateway, loaded native/Browser proofs and activation;
the standalone launcher still leaves memory disabled. No installed app/settings or
private speech source changed. `c987f40` passed both Mac jobs and Debian
application/Home checks; binary notices remain the packaging gate.

## September 30 Codex shared-host memory wiring

[Host memory integration](CODEX-INTEGRATION.md#shared-host-memory-wiring-and-pre-turn-stop)
now connects an explicitly injected shared client to scoped source/recall tools,
pre-turn context, durable capture, historical-child cutoffs and activity owners.
Stop cancels lookup before dispatch; stale native events cannot acknowledge
queued work. Native idle inventory and subsequent child/hook/voice activity
govern Browser processing windows. Shutdown awaits removed-worker cleanup.
Build/type, 350 root Node and 56 Browser tests pass on Linux. New host wiring is
synthetic-boundary qualified; pinned context and actual isolated memory-companion
proofs also pass. Main launcher still leaves memory disabled pending actual
pinned-host/companion, controlled inference, failure and both-surface tests, then
activation. Continue those C6 proofs, not another replacement-context spike.
`12f6608` passed Mac and Debian application/Home checks; binary notices remain
the packaging gate. No installed configuration or private speech source changed.

## September 30 bounded versioned continuity qualification

[Continuity transport](CODEX-INTEGRATION.md#versioned-continuity-transport-and-native-compaction)
now separates a current-request manifest from bounded untrusted data fragments,
preserves Unicode without truncation, retains voice/text source provenance and
omits fresh historical-child recall. Seven new contracts include actual pinned
Codex fragment dedupe, exact reply/edit inheritance, supported native compaction
and restart. Build/type and 343 root Node tests pass on Linux. Host memory is
still disabled; continue scoped source/recall tools, pre-turn cancellation,
capture/activity/branch cutoff wiring and full C6 qualification. No private
native store or installed configuration changed. Preceding `1f62a80` passed both
Mac jobs and Debian application/Home checks; binary notices still block packaging.

## September 30 Codex chat/tool connection qualification

The existing Desktop/Browser setup check now runs a
[pinned Codex tool round trip](CODEX-INTEGRATION.md#codex-model-and-tool-connection-check)
in temporary state, with a pure nonce/receipt tool and no environment access.
Host-owned evidence is tied to profile revision and runtime; shutdown cancels
checks, and setup/maintenance cannot race them. Build/type, 336 root Node,
56 Browser and three Qt setup tests pass on Linux, including actual pinned Codex
with synthetic inference. No live model/account or installed app was used.
Continue real provider/account qualification and remaining C0–C9 work. Preserve
the publication boundary and core-chat priority below; do not copy more private
speech source or change installed settings.

## September 30 publication review and core-chat priority

The owner accepted keeping the reviewed work without deleting repository history
and prioritizing Codex chat/tools before further speech work. No additional
private speech source is authorized for public copying. The test archive added
at `c9f9067` was audited byte-for-byte; six source files and the MIT license match
the previously public 0.1.16 package, and only the service bridge differs. No
credentials, recordings, installed configuration or private Git history were
found. Retain the work; preserve installed applications and private state.

`c603a46` passed both macOS jobs and Home's container check. Debian exposed a
loaded-Chromium test race: the source-history snapshot preceded native turn/end.
The test now waits for terminal operation status before asserting Branch leaves
source history unchanged. This is a fixture timing correction, not qualification
of the remaining release gates.

## September 30 spoken style and late audio rejection

[Request-scoped voice guidance](CODEX-INTEGRATION.md#spoken-input-style-and-interrupted-synthesis)
now covers starts, steering and queue promotion, with an explicit typed-input
reset. Pinned native/Browser synthetic proofs verify provider context and clean
display history. All 328 root tests pass; the added seventh focused voice test
also proves late cancelled synthesis cannot play into the next generation.
Home's CI build-input omission is corrected; the full local container build and
packaged prompt-service probe pass with no test archive in the final image.
Continue C7 structured expressive replies, hands-free/physical acceptance,
C6 production memory, subscription eligibility/login and all C0–C9 gates.

## September 30 shared Codex voice transport

[Codex speech integration](CODEX-INTEGRATION.md#codex-speech-through-the-shared-desktop-and-browser-engine)
now joins the shared host, confirmed operation IDs, public reply streaming,
scoped cancellation and both existing voice interfaces. Actual offscreen Qt
hold/release and Browser native-worker proofs pass with real pinned Codex and
synthetic device/model/ASR/TTS boundaries. Build/type, 327 root Node, 56 Browser
and 569 native tests (567 pass, two Mac-only skips) pass. Requires the proposed
Resonant Voice 0.1.17 scoped bridge at `cbf956d`; old companions fail explicitly.
The minimal MIT test archive is reviewed, hashed and development-only.
Continue C7 expressive/voice style, full hands-free and interrupted-generation
proofs, full dependency artifact and physical Linux/Mac audio qualification.
No installed service/app or Qwen/Breeze configuration changed. `b917153` passed
both Mac jobs; Debian still stops at native-binary packaging review. Full C0–C9,
including subscription login and production memory, remains unfinished.

## September 30 Mac guard cleanup correction

Mac `29cb4c9` CI exposed a redundant post-exit group KILL returning EPERM. The
[ownership correction](CODEX-INTEGRATION.md#guard-ownership-correction-from-macos-ci)
leaves cleanup with the live guard and avoids signaling a numeric group after
its owner exits. Build/type and 321 root tests pass locally, including both actual
native command crash cases. Await the new Mac run before claiming parity. Debian
at `29cb4c9` reached the existing unreviewed Codex binary packaging gate.
Continue the C7 trusted voice client and native/Browser wiring against Resonant
Voice PR #3 (`7267ad8`), while retaining the full remaining C0–C9 requirements.

## September 30 native crash proof and speech dependency

[Crash and speech checkpoint](CODEX-INTEGRATION.md#native-command-crash-qualification-and-speech-dependency)
adds actual pinned Codex PTY and background `exec_command` cleanup after owner
SIGKILL. The tool fixture finishes its root turn first and proves native idle
inspection still sees the background terminal. Both separate native groups stop;
321 root tests pass. Arbitrary escaped daemons remain outside this evidence.
C7 now has [Resonant Voice PR #3](https://github.com/ManoloRemiddi/resonant-voice/pull/3),
source `7267ad8`, development 0.1.17, with a scoped Codex bridge and host-expiry
cleanup. All 37 speech tests and the isolated real-DSH lifecycle fixture pass.
Continue the Augmentor host bridge, exact public-text/request association and
both voice surfaces, then dependency/artifact and physical audio qualification.
Voice stays disabled until this wiring works. No installed apps or model settings
changed. Full C0–C9 remains active, including subscription/account, memory and
packaging gates.

## September 30 Codex crash cleanup guard

[Process guard](CODEX-INTEGRATION.md#process-group-cleanup-after-an-owner-crash)
now keeps POSIX group ownership alive if the Augmentor RPC owner is killed.
A private liveness channel triggers scoped cleanup; wrapper exit also retires
helpers. Normal shutdown sends only one TERM to preserve native graceful cleanup.
Build/type and 318 root tests pass; 13 final transport cases include host SIGKILL,
an ignored-TERM helper, unrelated-process survival and single-TERM behavior.
The maintenance checkpoint `25f4ba6` has Mac run `36759092419` active; its Validate
run is `36759092307`. Prior `3c00243` Debian checks reached the known unreviewed
Codex binary gate; its Mac run was cancelled. No installed apps changed. Continue
native shell groups that escape the guard, unknown-native-identity recovery and
the full C0–C9 integration; simultaneous owner/guard death is not qualified.

## September 30 Codex maintenance native-idle verification

[Maintenance verification](CODEX-INTEGRATION.md#native-idle-verification-before-maintenance)
now freezes admission before reading every worker's native child, terminal, goal
and hook state. Host-wide revision checks reject activity during later-worker
inspection. Concurrent preparations share verification; cancellation is refused until
it settles, and failed checks preserve the previous admission policy. Build/type,
317 root Node and 55 Browser tests pass. Prior `3c00243` Mac and Validate runs
were still active when checked. No installed apps changed. Continue crash/orphan
ownership and unknown-native-identity recovery plus the remaining full C0–C9 plan.

## September 30 Codex bounded worker pool

[Worker reuse and admission](CODEX-INTEGRATION.md#bounded-worker-reuse-and-creation-admission)
now replaces the hard idle-capacity stop with serialized reservations and
least-recently-used verified-idle retirement. Request leases protect in-use
workers; active/unknown work and paused queues retain their outcome rules.
A durable pre-dispatch flag makes capacity/initialization refusals retryable
without guessing about a native creation. Older unknown records remain blocked.
Build/type, 314 root Node and 55 Browser tests pass. The pinned host/fork proof
uses two chat workers across branches, edits, restart and recovery without
replaying paused input. Prior `7f85c2a` passed both Mac jobs; its Debian application
checks passed and packaging still rejects the unreviewed Codex executable. No installed apps changed. Next extend native background-work verification to
host maintenance/shutdown, which still relies primarily on product-ledger state,
then continue orphan and unknown-native-identity recovery and full C0–C9.

## September 30 Codex worker-release prerequisite

[Native idle evidence and release fencing](CODEX-INTEGRATION.md#native-idle-evidence-and-worker-release-fencing)
checks every loaded thread, background terminals, unfinished goals, hook activity
and changing native notifications before release. Incoming worker requests wait
for release and resume the original thread; failed release preserves the worker.
Build/type and 307 root Node tests pass, with real pinned idle-inventory evidence
and release/queued-request race coverage. Automatic idle-worker reuse is **not
yet implemented**. Continue bounded pool admission with request reservations;
current capacity refusal can leave a pre-dispatch creation falsely unconfirmed
and must be distinguished from an actual lost native reply. Full C0–C9 remains
open; no installed apps changed. Prior `2ef08a8` Debian packaging still blocks the
unreviewed binary; Mac run `36755663211` was still active when checked.

## September 30 Codex interrupted fork recovery

[Known-ID fork recovery](CODEX-INTEGRATION.md#recovering-a-fork-with-a-saved-native-identity)
now verifies an interrupted child's saved native history and opens that same
thread on a repeated client request. It never repeats `thread/fork` or model
inference. Changed profiles, incomplete/mismatched history and failed durable
readiness keep the index unconfirmed. Build/type and 302 root Node tests pass;
final real pinned-runtime fixtures cover restart and each failure path. A lost
native reply before its ID was saved remains unknown and is never guessed.
No installed apps changed. Continue worker lifecycle/orphan recovery and the
remaining full C0–C9 plan. Previous `8d9d9e7` CI runs were still active when last
checked: Mac `36755147294`, Validate `36755147302`.

## September 30 Codex Branch/Edit client checkpoint

[Desktop/Browser Branch/Edit](CODEX-INTEGRATION.md#desktop-and-browser-exact-branchedit-controls)
now enables the existing transcript controls with persistent request identity,
child attachment and exact host boundaries. Pending intent survives client
restart; only authoritative absence clears rejected creation. Real offscreen
Qt and loaded Chromium proofs cover branching, first/latest input edits,
original-history preservation, tool-context inheritance, draft restoration and
reload without duplicate submission. Build/type, 302 root Node and 55 Browser
tests pass; the full native suite ran 569 tests, with 567 passing and two
macOS-only skips. A repeated Qt proof now waits for asynchronous Send readiness.
Prior `d5209a3` passed both Mac jobs; Debian checks passed before the known
binary-review packaging failure. Installed applications remain unchanged.
Continue unknown-creation reconciliation and the remaining C0–C9 requirements;
subscription login, full memory/voice, packaging and live/installed gates remain.

## September 30 Codex exact fork host checkpoint

[Exact fork host foundation](CODEX-INTEGRATION.md#exact-fork-host-foundation)
adds durable `session.branch`, exact display-to-native boundaries, native-store
ownership, verified history and a short-lived creator to release Codex's writer
lock. Source and child retain independent product ledgers/queues. Lost replies
and mismatched history cannot replay creation. Build/type and 301 root Node
tests pass, including actual pinned-runtime and shared-host synthetic-provider
proofs. Branch/Edit UI flags remain disabled pending client and real UI work;
unconfirmed creation reconciliation and full C0–C9 remain unfinished. Prior
Browser source passed Mac CI; Debian application checks passed and packaging
still fails the unreviewed binary gate. No installed application changed.

## September 30 Codex Browser queue checkpoint

[Browser queue controls](CODEX-INTEGRATION.md#browser-queue-controls-and-snapshot-ordering)
now share native admission/steering/removal and durable pause. Compact composer
rows retain unknown text; exact IDs prevent duplicate delivery and stale targets.
Persisted revisions suppress older poll snapshots. The loaded Chromium fixture
qualifies real Enter/Steer/Remove, panel reload, same-turn correction, removal
without model delivery and next-turn FIFO input with pinned Codex/synthetic
Responses. A race between Steer and immediate typing is fixed by serializing
queue actions and submissions. Build/type checks, 294 root Node and 53 Browser
DOM tests pass. No installed app/profile changed. Previous `3fd287b` passed both
Mac jobs; Debian application checks passed and packaging still blocks unreviewed
Codex binaries. Continue exact fork/edit and the remaining C0–C9 requirements.

## September 30 Codex native queue checkpoint

[Queue controls and pause](CODEX-INTEGRATION.md#native-queue-controls-and-durable-pause)
enables existing native Enter/Steer/Remove controls with subscription baselines,
atomic promotion and delivered-message correlation. Stop pause survives restart;
an explicit idle Send resumes FIFO waiting input. Unknown work is never removed
or replayed, and aggregate queue size is bounded before admission. The real
offscreen Qt/controller/IPC/pinned-Codex fixture verifies reconnect, removal,
same-turn steering and next-turn delivery with a synthetic provider. Build/type,
293 Node, 48 Browser, eight queue Qt and 16 Codex Python checks pass locally.
Browser running-turn queue controls, fork/edit and the remaining C0–C9 work are
still unfinished; no installed app changed. Preceding `0f96407` passed Mac CI;
Debian application checks passed but packaging still refuses unreviewed Codex
native binaries. Check the new commit's CI before claiming Mac source parity.

## September 30 Codex durable steering checkpoint

[Active-turn steering](CODEX-INTEGRATION.md#durable-active-turn-steering) now
uses exact target/client identities and durable admission through the shared
host. Real pinned Codex consumes the correction once in the existing turn and
preserves both user IDs after host restart. Lost acknowledgments remain unknown
until native client-ID reconciliation; no correction becomes a new prompt.
Build/type checks and 289 Node tests pass, plus the final shared-host fixture.
Existing native/Browser queue presentation, snapshots, queued-item promotion
and removal still need integration before enabling the UI. Exact fork/edit and
remaining C0–C9 gates remain open; installed applications are unchanged.

## September 30 Codex paginated recovery checkpoint

[Native-history recovery](CODEX-INTEGRATION.md#paginated-native-history-recovery)
uses turn/item pages, validates complete reads before ledger reconciliation and
shares the result with display restoration. Real pinned Codex with one-item pages
preserves client IDs and command output. Build/type checks and 285 root Node
tests pass. A failed later page keeps unknown work unresolved without replay.
The context probe also confirms that clearing collaboration-mode developer
instructions retains earlier snapshots; memory remains disabled pending the
replacement contract. Full C0–C9, packaging review and installed qualification
remain unfinished. This source checkpoint does not change installed apps.

## September 30 Codex memory foundation checkpoint

[Memory foundation and context evidence](CODEX-INTEGRATION.md#memory-capture-foundation-and-context-api-qualification)
adds a tested capture/lifecycle adapter, but does not activate memory in the
Codex host. Real companion tests preserve committed text, deduplicate replay,
respect skipped paused records and admit no idle inference. Pinned Codex proves
that `additionalContext` preserves earlier snapshots in model history even when
keys change/disappear and after restart. Do not use it as a supposedly replaceable
memory slot or count its fragments as new user messages. Continue C6 context,
host/lifecycle/profile wiring, scoped tools, compaction and fork exclusions.

Local build/type checks and 281 root tests pass; five final focused contracts
cover the adapter and real context transport. At `cf220f7`, macOS and Home CI
passed, as did Debian's application/Chromium checks. Debian remains blocked at
native executable review. Full C0–C9 completion is still outstanding.

## September 30 Codex paired Home checkpoint

[Home integration evidence](CODEX-INTEGRATION.md#paired-home-tools) records the
shared NAS tool bridge for new Codex chats, persistent request ownership, no
unknown-action replay, and server-checked request-specific cancellation. The
actual pinned Codex/native/Browser path, including resumed Browser tools, passes
isolated provider/NAS fixtures. Local validation: build/type checks, 276 root
Node tests, 48 Browser tests and 30 Home tests. Existing NAS deployments and
household devices were not changed or qualified. Old NAS versions cannot perform
Codex's scoped cancellation and never receive a broad-cancel fallback.

At preceding `372dcfe`, macOS and Home CI passed. Debian exposed a Chromium
fixture navigation race; the corrected proof waits for the extension document
and messaging API and passes locally. Follow the next CI run for runner evidence.
Continue the full plan: generic MCP, account eligibility/login, memory, speech,
remaining conversation operations, platform/device and release qualification.

## September 30 Codex draft improvement checkpoint

[Draft improvement](CODEX-INTEGRATION.md#apilocal-draft-improvement) now connects
both existing composers to a shared, bounded, tool-free Responses transformation
using the selected API/local profile and saved improvement instructions. Actual
native/Browser bridge fixtures verify no chat history or Codex worker is created;
subscription support and live rewrite quality remain unqualified. The preceding
real Plasma proof passed all three cases on exact `ce77fa6`; its disposable VM is
stopped. Both macOS CI jobs passed that source. Debian still blocks unreviewed
native binaries; a separate Home deadline-test race has been made deterministic.
Local validation: build/type checks, 270 root Node, 48 Browser, four native
prompt-editor and 29 Home tests pass.
Continue C0–C9, especially account eligibility/login, Home/MCP, memory, speech,
remaining conversation operations and installed/device qualification.

## September 30 Codex consented desktop checkpoint

[Desktop evidence](CODEX-INTEGRATION.md#consented-desktop-tools-and-plasma-vm-evidence)
records the shared desktop tool bridge, durable consent/call admission, fresh
observation tokens, sharing cleanup and crash recovery. The actual native adapter
and pinned Codex pass a real isolated Plasma Wayland task: declined consent, screen
pixels, exact Kate saved-file contents and Stop during partial typing with no
replay. This uses staged source and a deterministic provider, not the owner's
installed app or a live-model vision test. Build/type checks, 265 Node tests and
16 focused Python cases pass. Continue the complete plan: Mac/device and actual
Qt UI qualification, OAuth, Home/MCP, prompt improvement, memory, speech, remaining
conversation operations and native binary distribution gates remain open.

## September 30 Codex image qualification checkpoint

The [image checkpoint](CODEX-INTEGRATION.md#image-qualification-and-actual-browser-screenshot-transport)
adds explicit synthetic-image checks in both setup forms and conditionally enables
browser screenshots in new Codex chats. The loaded Chromium proof found and fixed
the toolbar/activeTab permission mismatch and now verifies actual JPEG transport
through pinned Codex, alongside DOM actions and rendered replies. Type checking,
build, 256 root Node tests, 48 Browser DOM tests and three native setup cases pass.
The model remains synthetic; this does not qualify live vision, OAuth or installed
artifacts. Continue the full C0–C9 plan: desktop tools, prompt improvement, memory,
voice, account eligibility/login and packaging are not finished. Previous macOS
CI passed; Debian still blocks the unreviewed Codex native executable inventory.

## September 30 Codex runtime foundation

[Implementation evidence](CODEX-INTEGRATION.md) records the pinned 0.159.2
app-server transport, durable submission ledger, session driver, shared host and
private IPC. The real Linux binary passes streaming/tool/Stop/reopen and host
restart against a synthetic Responses endpoint; 21 focused tests pass. The real
local Qwen endpoint rejects the Responses instruction layout, and the pinned
runtime no longer supports Chat Completions. See the evidence guide for the CI
sandbox fixture and license corrections. This is partial C0/C1 work. Continue the full
[build plan](CODEX-INTEGRATION-PLAN.md): service supervision, profiles, both actual
surfaces, login, tools, memory, voice and release qualification remain. Codex is
not yet selectable and no installed application was changed.

The next source checkpoint adds API/local profile records, OS credential-store
plumbing, standalone host startup/crash recovery and a thin native adapter.
Focused coverage is now 27 tests, the root Node suite passes 220, and the isolated
native suite runs 551 with two skips. The real native adapter passes against the
shared host and synthetic model, but actual Qt setup/send qualification remains.
Secret Service is unavailable/locked on the development host, so its positive
store proof remains pending. At `3ff5c5d`, Mac 14/26 bundle workflows pass and
Debian packaging refuses the unreviewed Codex native executable; complete the
native dependency inventory rather than bypassing that release gate.

The following setup checkpoint makes Codex selectable in development source and
adds API/local profile forms to native and Browser settings. Both forms share the
same host and credential-store boundary, with explicit text-only provider checks.
The actual Chromium native-messaging bridge passes the pinned-runtime fixture
without a Desktop window. Root Node tests pass 225 and Browser DOM tests pass 45;
the native suite runs 554 with two skips, including three new Qt setup cases.
See the implementation evidence for the validation
limits. Continue C3 real UI/tool/approval qualification and C4–C9; source selectors
do not establish a finished integration or installed release.

The approval checkpoint adds a shared one-presenter broker for Codex command and
file-change approvals, with fresh reply capabilities on presenter transfer and no
persistent grants. Both real client bridges now deny a synthetic escalated command
through pinned Codex, which receives the denial and continues. Broker/socket tests
cover stale replies, disconnect and expiry. Structured questions, scoped dynamic
tools and actual approval-dialog qualification remain unfinished. Browser now adds
a per-document live-connection claim behind its shared host subscription; a second
panel cannot claim the same prompt. Browser DOM coverage passes 46 tests. See the updated
[implementation evidence](CODEX-INTEGRATION.md#one-presenter-approval-broker).

Structured questions now round-trip through both real client bridges and pinned
Codex with its default-mode question flag explicitly enabled. The shared broker
preserves IDs, rejects incomplete answers and returns no invented answer on cancel.
Browser uses a cancellable form; native reuses its existing dialog. Secret questions
remain unsupported. Root Node tests pass 234, focused Codex 41, Browser DOM 48 and
eight offscreen native interaction cases. Debian CI still stops at the unreviewed
Codex native executable inventory. Continue the full plan, including tool scoping,
OAuth, memory, voice and artifact qualification.

[Packaging inventory](CODEX-PACKAGING.md) now pins the complete observed Linux
Codex native payload and source inputs. The collector verifies 1,304 locked source
archives without rewriting Cargo resolution. The corrected nested-license scan
leaves 138 missing-notice sources. Another 53 exact-commit archives supply candidate
notices for 116 of those; 22 lack a retrieved candidate. Applicability and native
binary coverage remain explicit review work. The existing Debian gate is not bypassed. Continue its source
coverage work and the remaining runtime/product phases independently.

New Codex chats now bind the maintained shared persona through developer
instructions, preserving Codex's base instructions. The host snapshots and hashes
that guidance per conversation and reuses it on resume; existing chats without a
snapshot are not silently migrated. The real runtime fixture verifies exactly one
persona on initial and resumed inference. Scoped tools and prompt improvement are
still separate C5 work.

The maintenance checkpoint freezes Codex admission when shutdown readiness is
confirmed, including pending profile/thread work and saved unresolved operations.
It also suspends scheduled queue pumps; cancellation restores normal processing.
Five focused maintenance cases and the standalone socket proof cover these races.
The root Node suite passed 239 tests before the fifth focused case was added.
Installer orchestration and installed upgrade/rollback remain outstanding.

Subsequent CI exposed an upstream Git helper surviving its Codex parent and racing
fixture cleanup on Linux/macOS. Workers now own a POSIX process group and stop its
remaining members on close or wrapper failure. All 242 root Node tests pass locally,
including real Codex and two TERM-resistant descendant cases. Follow the next CI
run for macOS evidence; this does not resolve the native packaging inventory gate.

Linux maintenance now discovers and prepares Codex before closing surfaces, then
stops it through the private socket. A later refusal cancels preparation, and local
backups include Codex state without sockets. The actual isolated host exits through
this script; five Python cases and 244 root Node tests pass. See the implementation
guide for the remaining installed-upgrade and macOS coordination evidence gaps.

New Codex chats now expose scoped Browser tab/navigation/snapshot/click/type tools
through the pinned experimental dynamic-tool protocol. Calls are durable before
dispatch, executor replies are socket-owned, and writes require observed selectors
bound to the same tab/document. A real loaded Linux Chromium extension completes
an isolated snapshot/type/snapshot/click task and renders the reply through native
messaging and Codex with a synthetic model. All 252 root Node and 48 Browser DOM
tests pass. Screenshots/model image qualification, native GUI tools, memory, voice,
OAuth and installed release acceptance remain unfinished. See the current
[Browser evidence](CODEX-INTEGRATION.md#scoped-browser-tools-and-loaded-chromium-evidence).

## October 1 browser observation repair

[Browser observation repair](BROWSER-OBSERVATION-REPAIR.md) corrects early pruning
of unread browser results, adds direct original-result recovery and paged DOM
reads, and keeps explicit observations from replacing the action target. Shared
DSH/Pi and Chromium checks pass; installation evidence is recorded in that guide.
Compatible Linux release `20261001-161942-544b2e90` is selected, both shared
personal adapters are active, and the restricted real local model correctly reads
the saved Amazon product price. Chromium extension Reload and fresh live-site
acceptance remain pending; existing native windows retain their earlier build.
[PR #26](https://github.com/ManoloRemiddi/augmentor-agent/pull/26) includes the #21 dependency and current main.
[Matched 0.2.13 public previews](RELEASE-0.2.13.md) are published with verified
anonymous Linux/Mac downloads. The live website serves the matching downloads
and prompt; package checksums, Pages deployment and source tests are verified.
Preserve the selected compatible application/SDK build when staging this repair.

## September 28 task reliability correction

[Task reliability](TASK-RELIABILITY.md) owns binary tool-evidence protection,
changed-command error checkpoints, bounded recovery reassessment and restored
effective-reasoning visibility. Model/GPU settings are preserved. Read the guide
for fixture versus real-model evidence and installed adoption boundaries.
Implementation through `70c5c79` is selected and running in all three Linux windows
as `20260928-093018-2d4431f6`. Both shared DSH presets use the updated adapters;
model settings and saved conversation selections were preserved. At that September 28 checkpoint, PR #21 was draft and Mac/public downloads
were unchanged. PR #21 is now merged and included in the 0.2.13 previews above. After two unsuccessful full-preset checks,
the final read-only retest identified the correct control in 79 seconds / six calls.
Physical standby/wake remains untested; xhigh reasoning and task latency remain.
## September 30 application SDK foundation

[SDK foundation](APP-SDK.md) owns the DSH-only application contract, exact tool
grants, recoverable profile installation and experimental workspace voice toggle.
The SDK is a separate private repository; product changes belong here. Preserve
the owner’s independent third-app test. Source qualification is recorded there;
source success does not imply activation of any existing application.

See [embedded Browser and specialist workspaces](WORKSPACE-EMBEDDING.md) for product-owned embedding, scoped tools and memory.

## September 30 Codex integration build plan

The owner selected Codex-backed Desktop and Browser integration with subscription,
API-provider and local-model connection options. [The build plan](CODEX-INTEGRATION-PLAN.md)
records the shared host/adapter design, existing DSH coupling, authentication and
commercial eligibility gates, ten ordered work packages, acceptance matrix and
release/rollback requirements. Begin implementation at C0 against current main.
This is a documentation-only plan based on `b8e36a4`; no Codex runtime, login,
provider, memory, speech or installed-app behavior has been implemented or tested
by this planning change. Existing DSH/Pi defaults and installations remain intact.

## September 27 installed Chromium browser choice

[Browser choice qualification](MACOS-BROWSER-CHOICE.md) records the generic Mac
app chooser and Comet compatibility fix. The clean `3627dae` package passes actual
Comet/Chrome native-host chat, 130 Mac tests, Mac 14/26 and DMG launch/integrity
checks. Full Linux/Home/Browser/installed lifecycle and Mac 14/26 CI passed at
reviewed head `114a879`; PR #17 is merged as `9451682`. [Mac preview 3](MACOS-PREVIEW-3-RELEASE.md)
is published and the complete anonymous DMG download matches its checksum.
The website serves the new download and Comet/browser-choice guide. Owner
activation remains pending: the open dialog must close before safe maintenance,
and remote Accessibility control is denied. Preserve the working installed
`b8dac9d` app; do not confuse the published release with the running installation.

## September 27 Mac preview 2 publication — historical

The owner accepted the installed fix and requested public release. PR #16 is
merged at `482a63a`; the release carries the exact accepted `b8dac9d` app, not a
new runtime build. Read [Mac preview 2](MACOS-PREVIEW-2-RELEASE.md) for the DMG,
source provenance, release verification and fresh-install qualification. Keep
public preview limits visible. Linux downloads and the owner's installed Mac
are unchanged by publication. Historical checkpoints below retain earlier scope.

## September 27 live zoom correction

The owner accepts the flare fix. The earlier size slider only affected startup;
the shared replacement resizes the existing interface immediately and preserves
active work. Read [live zoom qualification](MACOS-LIVE-ZOOM-2026-09-27.md) for current
source, package and deployment evidence. The sealed `b8dac9d` artifact is now
installed on the 32 GB Mac, retaining the owner's 120% setting. Native pointer
drags and zoom during a real reply pass; model settings and conversations remain
intact. The older startup-only record below is
historical; do not reinstate its restart instruction.

## September 27 transparency and app size — historical checkpoint

The owner's remaining outline report is tracked in [the appearance correction](MACOS-APPEARANCE-2026-09-27.md).
The transparent effect window had an AppKit shadow; its shadow is now disabled.
The earlier performance fixture did not reliably trigger a flare and is corrected.
The shared Appearance slider adds uniform 75–150% sizing on the next window process
start, without interrupting active work. Read the record for qualification and
the actual installed build; do not treat source tests as an installed update.
The clean `7ff6712` artifact is now installed and live-chat tested on the 32 GB
Mac at 110%. One app/registration/Dock tile remains. Mac 14/26 validation passed;
a Linux maintenance exit race caught by package CI is corrected separately.
At `fa77135`, both complete workflows passed, including installed Linux lifecycle
checks and Mac 14/26. The installed Mac artifact remains the sealed `7ff6712` build.

## September 26 continued Mac recovery

The [recovery record](MACOS-RECOVERY-2026-09-26.md) supersedes the source gap status
below: guided setup/resize and shared rendering are integrated, the Mac second
shortcut is implemented, and Metal/OpenGL fixtures pass. Installed state:
the clean `c3a7fab` artifact is now installed and live-tested on the 32 GB Mac.
One canonical application/registration and one Dock tile remain; legacy previews
and helpers are retired. The record owns exact hashes, real/native versus fixture
evidence, the browser CI race correction and remaining publication boundaries.
Preserve the approved UI and private data; do not resume the old overlay workflow.

## September 26 shared flare rendering correction

[Flare fidelity](FLARE-FIDELITY.md) records the coarse-texture root cause and the
shared detailed-emission/bounded-fluid correction. Both platforms use the same
renderer; no UI layout changed. The 32 GB Mac now runs the verified replacement;
Linux has it selected while earlier open windows retain their builds. Read the
guide for exact identities, captures, CI and activation evidence. The earlier one-product audit
remains an analysis of the still-pending shortcut and release convergence gaps.

## September 26 one-product architecture direction and parity audit

The owner requires one Augmentor product across OSs, with common features and UI
behavior and platform adapters underneath. The [audit](PLATFORM-PARITY-AUDIT.md)
identifies the Mac second-shortcut gap in UI, storage, service protocol and
activation; the three shared instance tests pass on Linux and installed Mac
modules. It also records release drift between open embedding PR #12 and Mac
correction PR #13, and Mac CI's omission of several shared suites. Engineering
rules and the PR review template now require both-platform impact assessment.
The document includes the correction sequence and acceptance criteria. This is
an analysis/documentation change: no shortcut implementation, branch integration,
CI expansion, active-app restart or deployment was performed. Mac installed
application source remains `252215b` from PR #13; older entries below are dated
checkpoints. Begin implementation with the shared instance/shortcut contract.

## September 26 owner-requested Mac menu placement and resizing

Preserve the owner's approved UI: additional visible changes require permission.
Current source removes the recent DSH main-window row; Agent setup/Open DSH stay
in the three-dot menu. Cocoa rejected the native resize request, which the old
code ignored. The existing eight handles now have a logical-coordinate fallback
while supported Linux compositor resizing is retained. Five resize regressions,
117 Mac tests, 27 window tests, and eight synthetic pointer drags on the real
32 GB Mac's Cocoa window passed. See [resize behavior and installed scope](WINDOW-RESIZING.md).
The owner explicitly requested installation after the draft-preservation warning.
The sealed `252215b` candidate is now installed on the 32 GB Mac and reopened
normally, online/model-ready without connection or restoration errors. The owned
shortcut had relaunched the old window during the first attempt; pausing it via
its registrar and durable resume intent allowed safe activation. DSH settings,
connection and session metadata matched before/after. Both login services are
restored, installed integrity and overlay hashes passed, and the previous bundle
is retained as a backup. Mac 14/26 and full validation passed at documentation ref
`166e1ae`; see the resize guide for exact artifact and test scope. Public downloads,
Linux, the NAS and the other Mac were not updated.

## September 26 runtime-first Mac setup — earlier installed checkpoint

The owner reported the earlier installed form remained unusable. Fresh diagnosis
confirmed DSH was bundled but still unprovisioned, and the browser menu omitted
DSH authentication. Current source separates engine installation from model setup,
adds persistent Agent setup/Open DSH buttons, and uses DSH's native provider UI.
The owner requested activation: application code `60413de` is now installed,
DSH is provisioned and online, both login services are loaded, and the default
browser accepted the authenticated DSH opening. Integrity and installed file
hashes passed. No model is configured yet; live owner-model chat remains
unqualified. Both clean-build workflows passed at documentation ref `33b58ff`.
Read [qualification, the drained idle runtime, and installed scope](MACOS-GUIDED-DSH-SETUP.md).
The public preview DMG is unchanged.

## September 26 guided Mac DSH installation

The 32 GB Mac's public preview contains DSH but had no saved connection. The
native first run now offers **Install DSH** before connection recovery, streams
the managed installer's five stages, and retains failed settings for retry.
An incomplete bundle is diagnosed before offering an existing-DSH form.
See [the scoped evidence and deployment record](MACOS-GUIDED-DSH-SETUP.md).
The qualified candidate is now installed and reopened on the 32 GB Mac after
the owner closed its earlier window. Integrity, the native process and shortcut
service were checked; model setup remains unfinished. Both full validation and
the Mac 14/26 workflow passed at `6bead5a`. The published preview DMG is unchanged.
## September 27 tool context correction

[Tool context budget](CONTEXT-BUDGET.md) separates per-result trimming from the
model-relative compaction trigger. Both personal presets compose the existing
DSH pruner at step boundaries, retain original evidence with bounded excerpts,
and expose `/trim-tools` for idle conversations without inference. Repeated
identical outputs produce one reassessment checkpoint. Consult its qualification
and installed evidence before assuming a running host has adopted this change.

## September 26 public Apple-independent macOS preview

The owner approved publishing a clearly labelled macOS preview without Developer
ID or notarization after Apple enrollment failed; do not ask again for that
choice. [Release v0.2.12-macos-preview.1](https://github.com/ManoloRemiddi/augmentor-agent/releases/tag/v0.2.12-macos-preview.1)
is public for Apple silicon, macOS 14+. [The preview record](MACOS-PREVIEW-RELEASE.md)
owns exact binary provenance, checksums, source archives, test scope and limits.
PR #10 is merged; the binary was built from `ea128d6`, before documentation-only
publication records. Final-source Mac 14/26 and full Linux/Home/Browser/lifecycle
CI passed. Real native Send/reopen, Chrome native-host chat, managed DSH/plugin
setup and DMG copy/launch/seal checks passed on the 16 GB Mac with a deterministic
model. The earlier Qt library-replacement proof is identified separately.

[augmentoragent.com](https://augmentoragent.com/#installation) and its
[Mac guide](https://augmentoragent.com/macos.html) are deployed and verified.
The complete anonymous DMG download matched its published SHA-256; live platform
links, guide navigation and the Linux copy-button success state were checked.
The working personal Mac application and private models remain unchanged; temporary
proof apps and their registrations were removed. The normal user Open Anyway
dialog, manual browser folder chooser, physical speech and full privacy-permission
flows remain unqualified. Automatic updates and complete removal are not available
in this preview. The following dated checkpoints retain earlier evidence and are
superseded by this publication record where their status differs.

## September 26 public Mac download audit and signing preparation — historical

The owner requested a macOS download on augmentoragent.com. The fresh audit
found that the working personal install remains an ad-hoc development build;
Gatekeeper rejects it and clean-user DSH provisioning is not implemented. The
authenticated Apple account shows enrollment rather than certificate access.
See [the release operator guide](MACOS-RELEASE.md) for the candidate-signing
tool, actual tests, Apple prerequisite and remaining product/release gates.
The corrected recovery proof (`a4317cd`) passes the complete GitHub workflows.
No Mac binary was published, no website download changed and the working Mac
installation was not modified by this audit. Never package the owner's private
model profile as a public-install shortcut.

Follow-up source work adds [managed Mac runtime/model setup](MACOS-MANAGED-SETUP.md).
It passed real isolated launchd/DSH chat, service restart and conversation
restoration with a fixture provider, plus private-state and Qt form tests.
This supersedes the basic provisioning implementation gap above; full plugin,
signed installed, licensing, browser and update gates remain. The source feature
has not replaced the owner's working app, and no public Mac download is live.

At `4fdd8a4`, full validation and the managed first-run Mac 14/26 matrix passed.
The preceding Mac 26 run had an unexplained startup timeout; a passing rerun
does not establish its cause. The follow-up source corrects the service's
launchd scheduling class for interactive chat, adds private startup timings,
and retains failing fixture reports. See the managed-setup evidence before
calling this intermittent issue resolved. Apple enrollment remains pending.

The scheduling/timing correction at `81f3726` passed its own Mac 14/26 build,
managed chat/restart/history and post-use signature checks. The 16 GB working
installation remains unmodified and online/model-ready, with strict signature
verification passing. Five completed synthetic proof profiles were removed after
verifying their exact login jobs and shared socket peers were stopped; reports
remain in the non-indexed staging cache. The release guide now identifies the
published, checksummed extra-plugin artifacts and their missing dependency graph;
do not assume their exact package versions are available from npm.
Full Linux, installed-package lifecycle, Browser and Home validation also passed
at `81f3726`. Later documentation-only commits do not change those tested bytes.

## September 26 clean Mac installation and default shortcut

The duplicate development apps were removed and their application registrations
cleared. The canonical installation is now `/Applications/Augmentor Agent Desktop.app`
with one repaired Dock tile and a native icon. Its DSH runtime and owned integration
references follow that location; private model settings and conversations are retained.
Fn+Space is the default persistent shortcut, and clicking the icon opens rather
than toggles the window. See [clean installation evidence and remaining boundaries](MACOS-DISTRIBUTION.md#september-26-clean-installation-and-default-shortcut).
The old suspended qualification process no longer exists. Do not resurrect the
historical paused-process workaround described below. Public distribution still
requires the release gates, including signing/notarization.

## September 26 corrected Mac primary app activated — historical location

Autonomous activation is complete for desktop chat. The installed user
Applications copy passed Send-button and Enter requests in the **actual native
primary process**, including same-conversation restoration after reopening. It
was then reopened normally with test control disabled and left online/model-ready.
The desktop shortcut points to this copy. See
[installed native evidence and recovery details](MACOS-DISTRIBUTION.md#september-26-follow-up-corrected-primary-mac-app-activated).
The obsolete qualification window is hidden and paused to retain any draft in
memory; its private checkpoint records the displaced socket/lock. Do not resume
it alongside the replacement. That volatile preservation is not a durable draft
backup. Configuration and DSH data have separate private backups.
The earlier activation-pending report below is superseded. Public distribution,
voice and browser-extension qualification remain incomplete.

## September 26 desktop readiness correction — historical activation-pending checkpoint

The owner reported that the Mac still could not chat. The failure was reproduced:
an already-open pre-setup controller retained the missing legacy preset while
reporting online. The desktop adapter now verifies its preset before readiness.
The corrected packaged Qt window passed actual composer/Send and Enter tests
against DeepSeek, including same-conversation restoration after reopening;
445 native tests (one skip) and the full packaged DSH/Qt fixture passed.
See [the correction and activation boundary](MACOS-DISTRIBUTION.md#september-26-correction-verify-chat-readiness-and-the-actual-composer).
The corrected candidate is staged. The owner's old window still has a dialog
open; preserve its draft and finish activation after it closes. Do not repeat
the earlier claim that an online status alone proves desktop chat works.

## September 26 personal Mac model access

The owner requested their MX model access on the test Mac. The existing
`c03c32e` development bundle now has a private per-user DSH profile, matching
Augmentor integration, Model Picker 1.1.2 and launchd-managed runtime/model tunnel.
Exact catalog comparison passed (365 models, seven providers), a real DeepSeek
Flash reply succeeded, and the open desktop reported online/model-ready. The
secondary GPU endpoint is offline on the workstation too; no GPU settings changed.
See [Mac connection evidence](MACOS-DISTRIBUTION.md#september-26-personal-mac-model-connection)
for deployment boundaries. Keep personal credentials/configuration out of GitHub.
This does not complete the public installer, signing, voice or browser rollout.

## September 25 macOS distribution implementation

The owner authorized implementation and isolated network-Mac testing. See
[macOS distribution](MACOS-DISTRIBUTION.md) for the native launcher, complete
prepared DSH payload, hashed Python wheels, build/test workflow and exact evidence.
Native launcher and real packaged DSH/Qt proofs pass on ARM64 macOS 26.5.1.
This is development qualification; managed first-run, required plugin provisioning,
store migration, coordinated updating, production signing and permission acceptance
remain open. The build Mac has no valid Developer ID signing identity.
Linux installed selections, live model/speech settings and Mac registrations were
not changed. Do not present this source branch as a published Mac release.

## September 26 saved-prompt Enter restoration

[Saved prompts](SLASH-COMMANDS.md) again expand into the draft on the first Enter;
the second Enter sends. Desktop and Browser have separate keyboard handlers and
both are corrected. Tab/click still expand; Escape followed by Enter preserves
literal DSH command access when names overlap. See the guide for qualification
and installed adoption, which is distinct from source publication.

## September 25 source integration

The user requested merging the composer correction and other ready changes.
The integration combines Home/tray PR #6, shared Desktop/Browser/voice PR #7,
and composer PR #9, preserving their original commits. The host idle-baseline
reservation and Browser prompt-improvement send guard both survive conflict
resolution. The full sidebar entrypoint now verifies immediate transfer, duplicate
Enter suppression and preservation of a newer draft.

Combined source checks pass: TypeScript check/build, 194 Node, 44 Browser,
29 Home and 427 native tests (one native environment skip). GitHub package checks
remain the final merge gate. Installed selections and running windows are unchanged
by source integration; public download bytes require a separate release. Home's
remaining qualification work stays documented in [Home](HOME.md).

## September 25 composer submission correction

[Immediate composer feedback](COMPOSER-SEND-FEEDBACK.md) records the Desktop
idle-baseline race and Browser acknowledgment delay. Send failures now own draft
restoration; status notifications do not. Consult that guide for tests and installed
adoption rather than assuming a source update has reloaded open windows.

## September 24 Home tray launcher

The owner confirmed the installed launcher works and requested click-to-open,
click-again-to-close. The KDE adapter now resolves the actual Chromium dashboard
window on each click; explicit Open raises it. Release `20260924-205229-78c3c113`
is selected and its tray is running. Actual tray activation passed open/close/open
with one Home window and unrelated window IDs preserved. See the launcher guide
for platform limits and evidence. This supersedes the initial selection below.

[Home launcher](HOME-LAUNCHER.md) implements a lightweight Qt tray process for
opening an existing NAS dashboard through the installed browser. It remembers
only the dashboard address, requires no copied API key and starts no model/agent.
A stable entrypoint follows desktop.json; install after managed artifact promotion.
Native tests and a two-process singleton check pass. Managed release
`20260924-202032-d5e07a94` is selected; its Home tray is installed and running,
with live KDE registration and dashboard app-window evidence. Main/mobile and
secondary retain their earlier running builds; their drafts/work were preserved.
See [installation evidence](HOME-LAUNCHER.md#installed-linux-evidence--24-september-2026).

## September 24 sidebar animation and product name

The Browser prompt-improvement preview now rolls letters and settles before
committing, with cancellation and late-response guards. Chromium display metadata
uses **Augmentor Agent**. See the [latest shared-surface entry](SHARED-SURFACES-2026-09-24.md#restore-sidebar-improvement-animation-and-product-name)
for validation and installed adoption; the prepared extension requires Reload.

## September 24 sidebar presentation refinement

The user confirmed the corrected sidebar is working and requested a simpler
Browser presentation: always follow tabs, remove Follow and circular activity
controls/functionality, remove the outer border and brand label, and keep the
empty composer one line tall. Conversation title and shared control order remain.
See [shared surfaces qualification](SHARED-SURFACES-2026-09-24.md#sidebar-refinement-after-user-acceptance)
for source checks and local adoption. Chromium needs Reload after updating the
prepared extension folder; do not remove/reinstall it or interrupt native drafts.

## September 24 shared personal agent and voice

The user requests one personal agent in the floating window and browser sidebar.
[Shared surfaces](SHARED-SURFACES-2026-09-24.md) owns the new shared preset, host
voice engine, approval bridge and stopped-task status correction. Earlier
browser-only tool-policy statements are superseded for DSH personal sessions.
Read its deployment evidence before assuming a running extension has reloaded.
Combined Home/shared source `d24e2ff` runs in the secondary
window. Primary/mobile adoption and Chromium reload remain pending; preserve the
primary draft. This is a compatible development artifact, not a public release.

## September 24 Home runtime preview

[Home](HOME.md) now has a headless DSH host in `apps/home` and a constrained
Assist MCP policy in `adapters/dsh-home`. Canonical application code stays here;
private household deployment and operational records belong in the Home companion.
The user clarified that Home must be a lightweight NAS-owned capability available
inside existing Augmentor clients, with independent household hardware/models/API
configuration. A shared client adapter, pairing/settings and lightweight NAS page are implemented.
NAS runtime source e5e5764 is promoted with direct On/Off device cards and an
owner-only discovery snapshot, building on selected-device policy, model settings,
cancellation propagation and clean shutdown. The KP303 uses HA’s existing TP-Link
integration; its three lighting outlets and the Elgato light have controls enabled.
Four unlinked Tapo devices remain listed with setup status. See Home for evidence.
Earlier Desktop deployment was coordinated with the shared-surfaces task: combined
source d24e2ff / release 20260924-125950-12694ac7 was selected and secondary adopted it.
At that checkpoint main/mobile retained the preceding Home-enabled release to
preserve a draft. The later flare selection below supersedes that selected identity;
consult current installed status before any changes. Preserve drafts and active work.
The prepared Browser extension combines Home and Voice; reload/adoption is separate.
Home PR #6 remains unmerged. Source synchronization with public main does not
redeploy Desktop or alter the separately coordinated shared-surfaces PR #7.
Full resource/release qualification is pending. A finite NAS availability pilot is
running; it is not a completed seven-day workload/physical-device qualification.
New configuration defaults to owner-selected registered entities; the earlier
Assist MCP mode remains an explicit compatibility preview. Read the guide for
exact fixture/live evidence and limits before expanding device access.

exact fixture/live evidence and limits before expanding device
access. This preview does not change the installed Desktop or Browser release.

## September 24 desktop flare ownership

The [0.2.12 release record](RELEASE-0.2.12.md) tracks the managed transient
activity canvas correction, workspace/stacking proof and public download status.
PR #8 is merged and 0.2.12 is published. Website downloads select the new bundle.
Home/shared-surface previews remain separate; this release is based on public main.
The compatible local flare patch is selected in `20260924-140435-fa4c42f4`;
open windows still need reopening. Preserve unsent drafts and active work.

## September 24 WebSocket security release

See [the ws security correction](WS-SECURITY-2026-09-24.md) for the `ws 8.21.3`
pins, Pi shrinkwrap/bundled-CLI exclusions, regression evidence and publication
boundary. The build/test/start preparation step is required after installing
with lifecycle scripts disabled. The [0.2.11 release record](RELEASE-0.2.11.md) tracks final qualification,
publication and installed selection separately from the original source candidate.
PR #5 is merged; 0.2.11 is live on GitHub and npm. Desktop and mobile are running
the recorded user-local artifact, online with voice available. Chromium extension
loading remains a separate user action; see the release record before claiming
Browser activation.

## September 23 canonical repository and license

Current development is [ManoloRemiddi/augmentor-agent](https://github.com/ManoloRemiddi/augmentor-agent),
branch `main`, for both Desktop and Browser. The clean public repository was
renamed from `augmentor-agent-source`; its public history is retained.
The old private repository is now `augmentor-agent-history` and is an archive.
Read [repository roles and preserved work](REPOSITORIES.md) before resuming old tasks.

Augmentor-authored code carries [MIT with Augmentor Resale Restriction](../LICENSE).
Personal/business use and modification remain free; resale needs Manolo Remiddi's
written permission. See [publication scope](PUBLIC-SOURCE.md).
Earlier binary releases retain their shipped licenses. Source or documentation
publication does not redeploy the installed application.

## September 22 native opening-notice visibility

Source `ee5d8f1` hides only the exact successful minimal-to-xhigh request-policy
notice from native live/history transcripts. Other DSH messages and underlying
events remain intact. See [visibility contract](BOUNDED-EXECUTION-RECOVERY.md#settings-and-progress)
and [selected versus running deployment](DESKTOP-DEPLOYMENTS.md#september-22-hide-the-routine-opening-reasoning-notice).
The tested compatible artifact is selected; existing windows still need reopening.

## 0.2.10 action-aware recovery and complete distribution

Recovery now consumes structured tool outcomes and blocks exact duplicate changes,
tracks existing jobs, permits inspection and respects concluding handoffs even after
truncation. See [contract and limits](BOUNDED-EXECUTION-RECOVERY.md#action-aware-recovery--0210-preview)
and [complete installation](COMPLETE-INSTALL.md). This is generic lifecycle policy;
it does not certify answer correctness or add a cross-session transaction ledger.
The complete bundle includes the adapter and all required plugins. Public download
and candidate-specific acceptance are recorded in the [qualification ledger](RELEASE-QUALIFICATION-0.2.10.md). Product artifact source is `ad4bc7d`; subsequent test-driver/documentation changes do not alter that immutable artifact.

## September 21 general response validity

The execution adapter now handles reasoning-only/blank terminal responses using
the same bounded budget as truncation. It emits a durable incomplete outcome on
exhaustion, preserves valid answers/tool handoffs and does not certify task success.
Read [the contract, qualification and remaining scope](BOUNDED-EXECUTION-RECOVERY.md#general-response-validity-correction--september-21).
No task-specific rules, memory replacement or generic artifact verifier were added.

## September 21 bounded execution recovery

Read [bounded recovery](BOUNDED-EXECUTION-RECOVERY.md) for same-turn truncation
recovery, limits, effective-setting visibility and real-DSH regression coverage.
It is DSH-only and does not automatically certify task completion. Consult its
deployment and retest evidence before assuming installed behavior.


## September 21 controlled memory correction

The previous unattended-memory lifecycle is superseded. Read
[controlled memory](CONTROLLED-MEMORY.md), [dual memory](DUAL-MEMORY.md) and
[operations](MEMORY-OPERATIONS.md) before touching its worker or queue. Capture,
context selection and inference admission are separate. The original model and
speech placement/settings remain unchanged. Source qualification includes real
DSH/Pi fixtures, native regression, real-model memory completion, streaming
cancellation and failed-page preservation. Source `edf7d76` is installed in compatible release
`20260921-011742-0b89b31a`; all three native windows have loaded it.
Installed selection is tracked in
[desktop deployments](DESKTOP-DEPLOYMENTS.md); source tests alone do not establish
which running window has adopted an update.

## September 20 voice latency update

The native voice path now uses a bounded startup/recovery playback reserve and
exposes stage timings without logging audio or text. Resonant Voice 0.1.16 adds
incremental CPU ASR during capture; complete-install component pins are updated.
See [native voice behavior and evidence](VOICE-SINGLE-BUTTON.md#incremental-recognition-and-buffered-playback--20-september-2026)
and [deployment selection](DESKTOP-DEPLOYMENTS.md). Full native regression: 395
passing tests. Recognition and playback fixes do not remove model prompt-processing
or reasoning time; no GPU/context/reasoning policy was reduced. The 0.2.8-compatible
native artifact is now running in the desktop, secondary and mobile windows
after the user-requested graceful restart. All three are online, with their
previous conversation/model preserved and `updatePending: false`. The 0.1.16
speech companion remains running.

## Complete installation and public distribution

See the [September 20 distribution audit](DISTRIBUTION-AUDIT-2026-09-20.md) and
[complete installer](COMPLETE-INSTALL.md) for current source/installed differences,
public-bundle contents, fresh-user setup and the next macOS phase.

## September 20 consistent desktop updates

The user subsequently performed a physical reboot and reported that everything
worked. Future desktop changes must use [desktop deployments](DESKTOP-DEPLOYMENTS.md).
Login, menu, shortcuts, recovery and mobile share `desktop.json`; `augmentor-update`
stages separate artifacts, validates promotion, records identity and retains the
previous selection. Do not revive the old preview-folder deployment workflow.

## September 20 startup correction

Startup/recovery implementation: `2dca65f`; Adaptive Reasoning correction:
`15d9981` / package 0.2.2. Read [restart reliability](RESTART-RELIABILITY-2026-09-20.md) before changing
launchers or investigating another offline desktop. It records two independent
root causes, the corrected adaptive plugin, the installed service/deployment
contract, preserved histories and actual cold-start/crash/recovery evidence.
Do not restore the old hard-coded login launcher or move diagnostic events back
into conversation logs. The September 19 qualification below remains historical.

## Source of truth and retrieval

GitHub is the durable source of truth for source, decisions, run instructions,
contracts and evidence summaries. Local conversations, ignored `outputs/` and
an individual machine's installed state are not a substitute for this record.
Never publish private transcripts, credentials, tokens, model weights or user
configuration to satisfy documentation completeness.

### Historical September 19 qualification (superseded repository location)

The following records the old private development state, not today’s checkout instructions:

- Historical private repository: [augmentor-agent-history](https://github.com/ManoloRemiddi/augmentor-agent-history).
- Historical development: branch `productization/shared-memory-and-desktop`,
  [draft PR #3](https://github.com/ManoloRemiddi/augmentor-agent-history/pull/3).
  Its source was exported into the clean public repository; use public `main` now.
- Last fully qualified implementation: commit
  [`29231fdf367fdade2aee74530785d29af2bee95e`](https://github.com/ManoloRemiddi/augmentor-agent-history/commit/29231fdf367fdade2aee74530785d29af2bee95e).
  Subsequent documentation commits do not expand its runtime evidence.
- Subsequent native voice correction: [buffered activation, echo guard and drag feedback](HANDS-FREE-IMPLEMENTATION.md#buffered-activation-and-playback-echo-protection--19-september-2026),
  based on `cc8845c`. Its own validation/deployment scope is recorded separately
  from the fully qualified product snapshot above.
- Speech repository: [resonant-voice](https://github.com/ManoloRemiddi/resonant-voice),
  `main`, package 0.1.14. Both repositories require the appropriate GitHub access.
- Product manifest: [`release/product.json`](../release/product.json), 0.2.9 preview.
  A version alone is insufficient to identify a development artifact: record its
  commit and artifact hash too.

Read in order: repository [AGENTS.md](../AGENTS.md), [current architecture](ARCHITECTURE.md),
[feature matrix](FEATURE-MATRIX.md), the [documentation index](README.md), then the
subsystem guide for your task. Dated evidence applies only to its stated build.
Historical plans do not override current source/contracts and maintained guides.
If these disagree, inspect the code, report the discrepancy and update the guide
alongside the fix instead of silently treating a plan as implemented behavior.

For a fresh clone:

```sh
git clone https://github.com/ManoloRemiddi/augmentor-agent.git
cd augmentor-agent
git status --short
git log -1 --oneline
```

For an existing working copy, inspect its origin, branch and changes first. Old
private-history checkouts stay pointed at the private archive. Preserve local
changes and port only selected, reviewed changes to a fresh canonical branch;
never merge private history or repoint an old checkout at the public origin.

## Reproduce development checks

Use tested Node 24.19.0. Install Python/Qt dependencies from
[`requirements-dev.txt`](../requirements-dev.txt), using a dedicated environment
or the matching system Qt packages. [`validate.yml`](../.github/workflows/validate.yml)
is the exact clean Debian dependency and test recipe; QtTest is needed for UI tests.

```sh
npm ci --ignore-scripts
python3 scripts/sync-version.py --check
npm run check
npm run build
npm test
npm run test:native
node --test apps/browser/test/*.test.mjs
```

Use the configured Python environment for `npm run test:native`. For locked DSH
qualification, follow `release/dsh/README.md` and the workflow's DSH environment
variables; a missing DSH installation is not a passing integration test.
[Tests](../tests/README.md) maps focused checks to subsystems. Physical desktop,
provider, audio and installed-package checks have separate prerequisites and
must not be confused with fixtures.

## Verified state

[CI run 35441917540](https://github.com/ManoloRemiddi/augmentor-agent-history/actions/runs/35441917540)
passed all three jobs for `29231fd`: Debian/source/native checks; installed
packages; packaged browser. It covered first run, actual pointer/clipboard,
DSH approvals/questions/exact forks, memory lifecycle fixtures, installation,
active-task refusal, interrupted configuration, upgrade, rollback and removal.

A separate real Hindsight 0.10.0 + local Qwen proof generated four synthetic
knowledge pages, recalled relationship preferences and project state after a
bridge restart, and checked person/project isolation. It used voice-labelled
text, not a physical microphone trial. The reproducible entrypoint is
`scripts/hindsight-proof.py`; results and limits are summarized in
[the September ledger](DESKTOP-UPDATE-2026-09-19.md).

Resonant Voice 0.1.14 passed 33 Node and 3 Python ASR tests plus real DSH lifecycle
and tarball install/remove checks with fixture LLM/TTS. Speech licensing and
human listening acceptance remain separate from code/test success.

## Historical September 19 installed preview

The worker/automatic migration described here is superseded by the September 21
controlled implementation above. Do not recreate its unattended queue processing.

The recorded local preview has Hindsight on loopback 8889, a persistent Docker
volume, CPU embeddings/reranking and one background worker. Memory inference uses
the existing local Qwen endpoint without changing the chat model or GPU settings.
The automatic memory adapter was activated from published source after DSH and
voice became idle. Journal migration continues asynchronously.

This is a dated observation, not a guarantee about a future machine. Read
`~/.local/share/augmentor-memory/active.json` locally to locate its actual release
and rollback backup. Use [memory operations](MEMORY-OPERATIONS.md) for checks and
[voice deployment](https://github.com/ManoloRemiddi/resonant-voice/blob/main/docs/DEPLOYMENT.md)
for speech state. Do not copy private local configuration into documentation.
Do not restart active DSH tasks or voice connections to load a change.

## Remaining work and evidence gaps

- Human two-session voice continuity and relationship quality; microphone,
  speaker echo/double-talk, interruption and latency acceptance.
- Longer memory quality/contradiction evaluation. Automatic memory currently has
  no supported per-person/project erase UI or multi-speaker identity recognition.
- Browser source controls require deployment/reload in the target profile;
  source/isolated acceptance is not proof of that profile's installed version.
- Fedora real desktop/browser acceptance, current macOS parity, public release
  and other [distribution gates](CROSS-PLATFORM-RELEASE-STATUS.md).

## Keep GitHub sufficient for the next agent

Every meaningful change should update its owning guide and any affected
architecture, feature matrix, data disclosure, setup, migration or test recipe.
Record what is implemented, what is installed, the exact tested ref, fixture vs
real-service evidence, and remaining work. Link new guides from the index.
Preserve dated evidence rather than relabelling old tests as new qualification.
Publish a reviewed commit and update the PR with scope and validation. A local-only
note or an unpublished branch is not a completed handoff. Merge/release status
must remain explicit; documentation publication does not itself merge a draft PR.

## October 3 matched Handy customer guides

The [Handy preparation](HANDY-INTEGRATION.md#october-3-alignment-and-matched-downloads)
now includes preview 2 Linux/Mac/Windows first-time dictation instructions and an explicit
Windows prohibition on replacing preview 1 with another build. Embedded guide
changes trigger the matching package workflows. Qualification/publication are
pending; physical microphone acceptance remains separate.

## October 3 voice fixture completion ordering

[Codex voice qualification](CODEX-INTEGRATION.md#october-3-browser-voice-fixture-synchronization)
now waits for the durable completion receipt after PCM before closing its private
browser fixture. This fixes the ordering failure in run 37119919501 without
changing product behavior or weakening identity/playback/completion assertions.
Matched Handy candidates are rerun from the resulting source; publication is pending.

## October 3 Windows broker fixture intake

The [Handy qualification record](HANDY-INTEGRATION.md#october-3-alignment-and-matched-downloads)
records passed x64 full install/repair/removal and a separate missing test import
path at `da70616`. Broker tests now retain actual Windows identity adapters in
their incomplete checkout and include the services path, preserving authentication
and missing-component assertions. Product code is unchanged; native gates rerun.

## October 3 companion fixture wrapper exit

[Windows shell evidence](WINDOWS-SHELL.md#october-3-companion-fault-fixture-cleanup)
now waits for both the authenticated peer and its distinct native wrapper after
a deliberate test supervisor kill, preserving kernel exit assertions and strict
folder cleanup. The product supervisor is unchanged. This follows ARM cleanup
ordering failure 37121482753; matched Handy checks rerun.

## October 3 broker exit and sealed interpreter

[Handy qualification](HANDY-INTEGRATION.md#october-3-alignment-and-matched-downloads)
records passed Windows IPC/ACL assertions and a fixture cleanup race after the
shutdown reply. Tests now wait for actual broker process exit. Broker startup
passes `-B` to preserve the native launcher's no-bytecode policy in a sealed
installation. The exact entries behind the subsequent intake mismatch were not
captured; inventory checks remain strict and native/package gates rerun.

## October 3 exact sealed Windows cache diagnosis

[Handy intake evidence](HANDY-INTEGRATION.md#october-3-exact-windows-intake-diagnosis)
now identifies only extra standard-library bytecode from the incomplete-checkout
fixture's direct interpreter launch. That fixture now uses `-B`; product startup
and strict package inventory checks remain intact. Matched gates rerun; customer
publication is still pending and the owner's selected release is unchanged.

## October 3 complete ARM64 payload recovery wait

[Windows recovery evidence](WINDOWS-INSTALLER-DECISION.md#october-3-complete-payload-recovery-observation)
identifies the final `9661eef` ARM64 failure: source Setup succeeded about 26
seconds after the five-minute observer expired, leaving verification/completion
unresolved. Observation is now bounded at ten minutes within a fifteen-minute
native envelope. Three timing cases and thirteen durability cases pass locally;
all matched source/native/package gates rerun. Preview-2 drafts remain private,
public downloads/website remain unchanged, and the owner's installation is untouched.

## October 3 Handy and current SDK source reconciliation

The Handy branch incorporates approved public main `550e274`, including PR #34's
SDK alignment. The Windows workflow retains both packaged SDK qualification and
the Handy/recovery checks; neither is dropped during conflict resolution. Both
voice-fixture completion observations are retained. Automatic PR qualification
was blocked by that merge conflict; provisional manual `c9f0363` runs are obsolete.
The reconciled source must rebuild/qualify all matching downloads before
publication. Private preview-2 drafts stay withheld; the owner's selected Linux
release and running dictation are unchanged.

## October 3 startup and rejected-update observations

[Handy startup](HANDY-INTEGRATION.md#october-3-first-response-observation-and-windows-diagnostics)
now separates the initial 60-second component response from ordinary 15-second
RPCs; settings/proof startup queries allow 75 seconds. The failed x64 `901fab9`
operation was not recorded, so disposable-only timing/stderr diagnostics now
identify it without exposing parameters or touching the installed owner profile.
Sixteen local broker cases pass; all matching candidates must qualify again.
[Rejected-update fixture cleanup](WINDOWS-INSTALLER-DECISION.md#october-3-native-rejected-update-dialog-cleanup)
also acknowledges only its own native modal dialog before its parent while
joining cleanup. The prior x64 progress proves rejection but not fixture exit;
fresh native qualification remains required. Preview-2 drafts stay private.

## October 3 native task-dialog button mapping

The x64 public packaged dictation probe passes at `6b82cdf`. Its separate updater
fixture hangs earlier, after the busy-work veto; the progress report confirms
`canShutdown: false`. Direct IDOK messaging did not complete native cleanup. [The owning record](WINDOWS-INSTALLER-DECISION.md#october-3-native-rejected-update-dialog-cleanup)
now records the wxWidgets task-dialog OK/IDCANCEL mapping and actual-button click,
with diagnostics retained before cleanup returns. This changes only the private
fixture; all final matched gates remain required and drafts remain unpublished.

## October 3 complete recovery confirmation

The full native x64 and ARM64 application qualification at `901fab9` completes
successfully in [run 37127526723](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/37127526723).
This confirms the bounded ARM source-restoration correction, including mandatory
health/completion and installed inventory checks. That run is a checkpoint, not
final-source qualification: newer packaged-startup and native-dialog fixture
changes require matching candidates to pass again before publication.

## October 3 off-state settings and installed lease proof

[The Handy lifecycle record](HANDY-INTEGRATION.md#october-3-explicit-off-state-refresh-and-maintenance)
fixes disabled settings refresh restarting the native component for model lists.
Three GUI-free cases pass for disabled refresh, disable without restart and
enabled setup reads. Windows disposable packaged proof now retains the actual
release identity and uses private runtime paths, requiring a real installation
lease while enabled and its release after disabling. The customer Windows guide
requires turning dictation off before maintenance. All matching candidates need
fresh qualification; the selected/running owner installation remains untouched.

The native `d82a721` dialog diagnostics prove busy-warning cleanup passes, then
identify the rejected-update warning as a task dialog without ordinary button
handles. The fixture now uses its documented logical-button message in that
case; actual x64/ARM64 completion remains a required gate.

## October 3 enabled editing and disabled Qt fixture coverage

[Handy qualification](HANDY-INTEGRATION.md#october-3-explicit-off-state-refresh-and-maintenance)
records both Windows installer gates and x64 customer lease/startup passing at
`048954d`. Linux's 841-case suite finds an old stale-save fixture typing while
disabled. It now exercises enabled editing without dropping any draft/revision
assertion; a separate actual Qt case checks disabled controls and status-only
refresh. The local production runtime omits QtTest; hosted Qt completion remains
required. Private draft downloads remain withheld and the owner is untouched.

## October 3 detached test-service accumulation

[Companion lifecycle](LIFECYCLE.md#detached-companion-retirement--october-3)
corrects the earlier global-singleton diagnosis: locks already isolate each
state directory, while completed fixtures retained detached prompt, memory and
dictation services. The fix bounds unused services, preserves accepted work and
enabled dictation, and prevents retiring processes from unlinking replacement
endpoints. The Pi fixture now removes its test state. 139 verified abandoned
host-test services were stopped; production and container proofs were retained.
A conservative Linux compatibility timer protects older local test checkouts.
Consult the lifecycle evidence and [installed selection](DESKTOP-DEPLOYMENTS.md)
for validation and adoption boundaries.

## DSH privacy on managed web launches, 0.2.16 candidate

Augmentor supplies both DSH telemetry environment flags and a final reporting
overlay on managed Windows web startup, Linux setup, explicitly wrapped Linux
web commands, recovery and backend qualification. The policy disables session
tracing, log uploads, inventory reports, product analytics and optional online
usage and preset widgets. Some plugin IDs are absent in minimal distributions.
Use the pinned CLI in release/dsh for the recovery and privacy tests. Also test
the newer CLI with an explicitly registered preset.

The overlay leaves the saved profile intact. An already running external DSH
server or an older service command requires its own configuration. This policy
does not impose a network sandbox. User-selected models, MCP servers, tools
and third-party plugins can still communicate over the network. Test actual
network behavior separately from configuration, including startup with a saved
provider credential and a local inference request. Never publish user profiles
or traffic captures.
