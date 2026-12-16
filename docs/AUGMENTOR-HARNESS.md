<!-- Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0 -->

## Recovering an expired session watch

The browser subscribes again when an authenticated event poll reports a lost
watch for the current conversation. It reads the saved history and pending
interactions using the same path as an event gap. It never repeats a prompt or
approval. A second consecutive loss before a successful poll requires reopening
the chat. Mismatched watches and authorization errors cannot start recovery.
A connection error can appear while the service is offline.

## Windows record latency

On Windows the Pi owner starts one Python record helper over inherited pipes.
A Node worker waits for the helper while the caller retains synchronous write
ordering. Every operation still checks the private directory or file through
the same Windows adapter. Each response must match the pending sequence.
A transport failure or timeout invalidates the channel. Restart the owner and
inspect saved state before retrying an uncertain operation. Standalone tools
retain the one-shot adapter. Unix storage is unchanged.

In a Windows 11 x64 source preview based on 0f47abe1, five short synthetic
prompts to an already loaded local model launched 56 to 89 synchronous helpers
per turn. Median elapsed time including history retrieval was 6.77 seconds.
Two fresh sessions with reuse took 1.21 and 1.23 seconds at the median,
with all ten requested answers exact. Startup, prompt caching and generation
vary. This test measures one workload and includes polling.

Run the compiled record-channel tests on Windows for actual private-file,
hard-link and junction checks. Portable tests exercise ordering, oversized
frames, uncertain acknowledgements and helper failures. These tests do not
qualify a packaged installer.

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


## Original session download workflow — October 15

The original MIT DSH **More actions → Download session log** menu, progress/error
modal and `/export` now bind the existing Pi Host. Seven additional verbatim
public inputs at `d743267388641bc76f17c45ce8b4c231aed1d32c` retain their original
MIT notice; the prior 608 selected GUI inputs stay unchanged (615 total). The
original layout/CSS/controller and English/Chinese dictionaries are retained.
The adapter changes the download filename to `augmentor-session-<id>.zip` and
injects the authenticated carrier. No DSH Host serializer, feedback backend,
analytics, dependency update or second AgentSession owner is introduced.

The source selector captures the exact saved Pi file and display journal, retained
observation journal/bodies, whitelisted runtime metadata, saved owned job records,
and verified delegate/desktop descendants. Every parent/job/child edge is checked
before capture and again at finalization; ordinary fork conversations and unrelated
sessions are excluded. Only declared user-message attachment references with exact
conversation authority are followed, using immutable content-addressed objects,
including a normalized image and its declared original. Upload receipts, unsent
drafts/queues, credential/configuration stores, memory databases, workspace files
and unreferenced uploads are not discovered or exported. The native file includes
its saved branches/entries; it is not a reconstruction of current effective context.

Metadata entries are labelled `serialized-runtime-metadata`; file entries retain
original bytes and SHA-256/size/complete-JSONL/incomplete-tail coverage. The final
manifest reports the selected native headers, session links, journal counts and
explicit missing optional sources. An initially absent observation body/journal
can be a reported gap. Missing known native files or referenced uploads, corrupt
complete JSONL, changed identities or object integrity failures refuse preparation.
A newly created SDK session may reserve a native filename before creating the file;
that case currently refuses export until saved native bytes exist. No model work
or SDK session loading is used to make an archive possible.

`HEAD /api/session.export?sessionId=<id>&includeDescendants=true` requires the
operator Bearer and exact same-origin/Host checks. It prepares immutable private
bytes and returns `X-Augmentor-Download` with a fresh, opaque **one-use 60-second**
URL. The browser GET carries that narrow grant, never the long-lived Harness token;
no filesystem path/session override or query is accepted on the grant route.
Read-only inspectors cannot prepare exports or see these controls. Concurrent GETs
consume one grant exactly once. Failed preparation stays in the original dialog;
`/export` consumes only its still-owned draft after browser handoff, preserving
later drafts and other conversations. The original success text means **download
started**, not completed or independently verified by the UI.

At most **two** captures/prepared/streaming downloads are admitted. Preparation is
limited to **two minutes**, an unused grant to **one minute**, and an active stream
to **ten minutes**. Existing snapshot ZIP32/record budgets below still apply.
Prepared and streaming leases veto maintenance; disconnect, explicit shutdown,
expiry and producer/sink failure join snapshot/compressor cleanup. Private scratch
is under the exclusive Host profile's `session-exports/v1/owner-<nonce>` directory,
with a private synced owner marker and root identity. Cold startup reclaims only
verified dead-owner scratch. Unknown/live owners and cleanup identity failures
preserve private evidence and disable export admission; a preservation marker also
prevents a later restart from deleting an unverified replacement. Host shutdown
continues closing its other owners if export scratch needs manual inspection.

The export manager compares full-width filesystem identifiers for source files,
snapshots and owner directories. New markers store device and file identifiers
as decimal strings. Recovery accepts earlier numeric fields only when they are
safe integers. An ambiguous marker leaves the directory in place for inspection.

Strict check/build and focused actual filesystem/ZIP, public controller/store,
Host/HTTP and Chromium tests pass locally. The browser proof downloads exact saved
parent/child/upload bytes, checks manifest hashes, preserves an unsent draft,
exercises `/export` in Light/Dark and retains the token after a missing-upload
refusal. Cold reads add no provider work or native changes; crash recovery and
one-use/inspector/origin boundaries are tested with independent authored profiles.
Initial retention-field/binary-decoding test mistakes and a pre-native-file fixture
assumption are retained. The first browser attempt retained an unchanged draft
after settings: the fixture now uses the established keydown-before-insert input
sequence; no product input behavior was changed to make that test pass.

At **49e23de492609bad9f22ef54e023584ff54b53bf** (application
**8c159cb719f56a8a76aabd2e694db72717822464**), the corrected frozen source/fresh
ordinary cohort each passes **654/two existing optional skips/zero failures**,
**116 files/all 53 Harness Chromium files**, two workers and unchanged deadlines.
All **1,045 compiled/3,348 tracked** inputs match. Application bytes remain exact
through the test/documentation corrections; the two original failed cohorts stay
retained. Focused 51/51, settled original Light/Dark browser download/text-color
checks, two intentionally failing isolated compiled guard-removal controls and
18 notice/packaging/private-boundary cases pass. The corrected archive/command
cases pass 32/32; original GUI/Office cases pass 8/8. Prior 608 GUI source/CSS,
Node and 151 production npm instances remain unchanged; seven verbatim MIT
presentation inputs are added. Nine sealed inventories/ten review processes,
selection, canonical changes and model/speech/GPU configuration bytes verify
preserved. [Portable source qualification and complete roster](../release/harness-session-export-qualification.json).

The source checkpoint now has the [separate sealed MX review](HARNESS-MX-REVIEW.md#export-and-live-context-review--october-15)
above with this export flow and live Context correction. Physical feedback,
guarded installed adoption and later OS artifact qualification remain separate.
The preceding **20261015-192847-cfb956a7 / 1b467d3** review stays unchanged.
No installed selection, owner conversation, credential, model or speech setting
is changed. This completes the source workflow wiring in steps 1–4 of the historical
foundation plan below; full migration and installed adoption remain open.

### Preceding hosted failures and fixture corrections

The completed **7ed52400** SDK run
[38785633828](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38785633828)
passes Linux/macOS and fails one Windows archive test: Windows returns **EPERM**
when the fixture attempts to rename over its open source descriptor. The test now
requires either the admitted swap plus archive identity refusal, or that exact
Windows OS refusal plus preservation of both original files and cleanup. It does
not skip the test or treat unrelated errors as success; the post-swap branch is
explicitly unexercised when the OS refuses the swap. This corrects a fixture
assumption, with no runtime change. Hosted verification of the new branch remains
pending; a passing Linux run does not qualify Windows behavior.

The same head's [Debian run](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38785634266)
fails an older command fixture's exact error substring after `/permission` gained
its capability check. That local failure is retained. Per-command unavailable
messages now match the supported permission/export/feedback boundaries, with
unchanged draft/action/write assertions. The two corrected files pass **32/32**
on Linux. These are separate from the frozen 8c159cb7 application cohort.
The preceding [Mac packaging run](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38785633923)
refuses unreviewed bundled MPL-2.0/LGPL-3.0-or-later suppliers; no allowlist or
binary-promotion gate was relaxed. Public/OS artifact qualification stays open.

The initial frozen 8c159cb7 source/fresh ordinary cohort retained **648 cases,
643 pass/three failures/two existing optional skips** in each copy. Two original
Chromium assertions still expected the pre-Export menu list/count; an Office
maintenance fixture built with `Object.create(Host.prototype)` omitted the newly
constructed `sessionExports.active` counter. The fixtures now require the original
Export row at its supplier grouping position and supply an explicitly idle export
owner. Runtime/GUI code and test deadlines/workers are unchanged. These failures
are preserved and followed by a new frozen source/copy qualification, rather than
being relabelled as passed or skipped.

## Session-export archive foundation — October 15

Historical checkpoint at 46ad4a9, superseded by the source workflow above where it lists unwired controls or missing lifecycle work.

The pinned MIT DSH export package supplies the original Header More action,
progress/error dialog, command controller and bounded fflate ZIP producer.
[Upstream package contract](https://github.com/deepseek-ai/deepseek-harness/blob/d743267388641bc76f17c45ce8b4c231aed1d32c/packages/session-query/session-log-export/README.md)
expects a browser download containing the root, sub-sessions and attachments.
Its DSH persistence serializer cannot represent raw Pi history faithfully.
The Pi adapter must therefore select original Pi/display files and verified
attachment/delegation sources while reusing the original download presentation.

This source increment selects only the pure compression section/types in
`packages/runtime/vendor/dsh-session-log-export/zip.ts`, with the original MIT
LICENSE and exact upstream/adapted hashes. DSH Host service arguments become an
entry iterator; a completion callback lets the owned adapter join producer
settlement. Compression/chunking/backpressure/abort bodies otherwise stay upstream.
No DSH Host or new package is loaded; fflate remains the existing pinned **0.8.3**.
Build validation copies/checks the selected source notices, and private notice
assembly retains the new supplier alongside prior licences.

Owned `ArchiveSnapshot` accepts only caller-authorized explicit root/file/ZIP-path
triples. It performs no directory discovery, model input, network call, SDK owner
creation or browser path resolution. Regular owned descriptors and root/path
identities refuse outside paths, redirected parents and file swaps. Raw bytes
are copied to private **0700/0600** scratch, hashed and read again at the same
captured prefix. Appends can continue beyond that boundary; a changed prefix or
object digest/size mismatch refuses. Optional JSONL observation parses complete
records only and records an incomplete tail without changing its original bytes.
The metadata inventory is a defensive copy, with portable ZIP paths and hashes.
Caller entries are frozen copies captured before observation, so a callback cannot replace an
already validated ZIP path. Streaming rechecks its private stored bytes.

`manifest.json` identifies **augmentor-session-archive/1**, source sizes/hashes and
JSONL coverage. It is an archive description, not a DSH or Pi import format.
The current ZIP32 safety budgets are **3 GiB input, 8 MiB aggregate path text,
1 MiB information, 32 MiB manifest, 65,534 source files** and **64 MiB per observed
JSONL record**. Oversized archives refuse; no partial success or byte trimming is
reported. Compression uses a 64 KiB queue/push boundary. Request/consumer/explicit
close cancellation joins the producer and source descriptors before `settled`.
Normal close removes only its owned scratch identity; a replaced scratch root is
preserved with an error. Automatic crash-orphan reclamation is not implemented.

Twenty authored filesystem/actual ZIP tests qualify source prefixes, exact
Unicode/binary data, incomplete tails, mutable caller entries, path/symlink and
atomic-replacement refusals, sparse oversized files, size/hash/JSON failures,
producer failure, consumer backpressure/cancellation and private scratch lifetime.
The initial 16-case prototype exposed premature cleanup completion and one invalid
information test used a helper default incorrectly; both failures are retained.
A separate mutable-entry control fails before the shallow snapshot correction.
No existing product failure is inferred from those unpublished prototypes.
At **46ad4a9**, strict check/build, **20/20** focused and **18** notice/packaging/
source-boundary cases pass. Both final compiled guard-removal controls fail their
original assertions: one removes immutable caller-entry capture, the other allows
cleanup to report settlement before the producer. Their exact variant/input/log
identities remain retained separately from the unchanged positive candidate.
Source/fresh ordinary each pass **615/two existing optional skips/zero failures**,
**111 files/all 52 Harness Chromium files**, two workers and unchanged bounds.
All **1,039 compiled/3,333 tracked** inputs match. The eight new compiled inputs
are the two modules/declarations/maps and the supplier LICENSE/SOURCE. Existing
GUI, spreadsheet and generated build-manifest content normalize exactly against
the prior source candidate's temporary overlay/chunk identities. Actual source/
copy bytes match; no sealed artifact is normalized or patched. Existing 608 GUI
supplier inputs and 151 production npm instances/Node remain unchanged. Nine
sealed inventories/ten review processes, installed selection, canonical changes
and model/speech/GPU settings verify preserved. [Portable qualification and roster](../release/harness-export-snapshot-qualification.json).
Current MX review **20261015-192847-cfb956a7** remains application **1b467d3**;
neither this archive layer nor the preceding 47dc3de live Context fix is in that
review. No export capability is advertised yet, and no owner data is exported.

Historical foundation acceptance plan (steps 1–4 are now implemented by the source workflow above; step 5 remains a release/acceptance gate):

1. Select root native/display history, retained diagnostics, verified delegated
   descendants and only declared/authorized attachment objects, with honest gaps.
2. Add operator-authenticated preflight and short-lived single-use browser download
   authority without placing the long-lived Harness capability in a URL.
3. Join prepared/streaming leases with maintenance/shutdown, timeouts, response
   disconnect and safe crash-orphan cleanup; validate source and child identities.
4. Reuse the original MIT Header/dialog/controller and `/export`, preserve drafts
   and read-only scopes, and verify an actual browser ZIP against cold originals.
5. Qualify the complete source/fresh artifact, physical MX workflow and later OS
   artifacts before installed adoption or any claim of DSH retirement.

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

[Cold owner name synchronization](PI-PLAN-MODE.md#cold-owner-titles-and-actual-manual-compaction--october-15)
now avoids repeating a saved native title when reasoning inspection loads its
existing SDK session. The public setter always appends; normalized equality skips
only that duplicate. Changed metadata still synchronizes. Exact native originals,
model/tool permissions and the single-owner lifecycle remain authoritative; source
qualification and running/installed adoption are distinct. At 24b53b9/runtime
6bc2b0d, source/fresh ordinary each pass 450/two optional skips/zero failures;
the actual local-Qwen original-GUI flow preserves exact cold history and reopens
the saved plan with no extra inference. Actual SDK manual compaction and pending
planning state pass separately. The preceding review remains bd03b15; Windows mode
and speech readiness remain open. [Portable qualification](../release/harness-plan-native-title-qualification.json).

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


[Installed MX Models qualification](HARNESS-MODELS.md#ordinary-and-installed-mx-qualification--october-13): runtime **340327d6a554094d9ce9d54dcdd0810c08e5b245**, release **20261013-002217-5b1307b9**, product **0.2.13**, artifact **91c9df4354d38dca589be0a231b0c6dd2e4b9559af5c7c923eff0268eedced05**, selected and running. Source and ordinary each pass **334/334** across 65 files, plus five notice/workspace cases. Guarded immutable adoption, actual installed GUI acceptance and all **23,880** entries pass, preserving all twelve histories/queues and owner profile/model/router state. Full migration/live/OAuth/virtual/advanced/privacy/public distribution/platform gates remain open; earlier source-only selection statements below are historical checkpoints.

Qualified implementation **340327d6a554094d9ce9d54dcdd0810c08e5b245**: [Original endpoint discovery](HARNESS-MODELS.md#endpoint-discovery-source--october-13) now connects the copied candidate picker to bounded OpenAI/Anthropic listings, with local installed catalogs, public Pi credential resolution, scoped page coverage and cancellation. Strict source check/build and 65 MX files pass 334/334 plus five notice/workspace cases. Three new runtime MIT files retain two verbatim/one marked records; three existing GUI files are marked for coverage/default hints, with layout/CSS and other supplier records preserved. Ordinary/installed/live/OAuth/virtual/advanced/full P0/P1 gates remain open; selected MX stays 95e0fb2 / 20261012-222001-6b609cae. No installed restart or owner state change occurs.

Qualified source **efc0dd564dd2ae2b68c86f50ad83fa53a8eea4a0**: strict check/build, **323/323** across 64 MX files and five notice/workspace cases pass. [Original Models settings source](HARNESS-MODELS.md) adds the copied MIT provider/editor/custom/model-list forms to private Pi configuration, preserving hidden fields and native ancestry, with stale-edit and unconfirmed-application guards. MIT GUI selection is 580 files (17 new verbatim); Apache dsh-context stays 108. Endpoint discovery, OAuth/virtual/advanced controls and complete P0/P1 qualification remain open. Source checks are recorded separately from ordinary and installed acceptance; selected MX and its running Host remain shortcut runtime 95e0fb2 / 20261012-222001-6b609cae. The prior Native PID is absent; this source turn performs no Native restart.

[Installed original Context Insights](DSH-GUI-ON-PI.md#installed-original-context-insights--october-11): runtime db98a93393a97f39d143295dba5db196798aef57, private MX 20261011-221239-d4a9b70d, product 0.2.13, artifact b99b5f256aee307bf4be29f74445d40ba18ce0e794657717bc6d431a79770cd0, selected/running. Source and ordinary Node 24.19.0 each pass 242/242 across 36 files; sequential guarded adoption and 21,779 installed inventory entries pass. Original Insights filters/charts/heatmap/cards use bounded retained Pi reads and reported SDK buckets; empty contexts stay unavailable. Eleven histories/queues and old original prefixes are preserved with classified title/lifecycle/index changes and no new inference/tools. Supplier licences/CSS/dependencies/native/model/speech settings remain preserved; full plugin/migration/live/privacy/public packaging/platform gates stay open.

[Installed original Context dialog](DSH-GUI-ON-PI.md#installed-original-context-dialog--october-11): runtime 3a112af4633d6259c1866650044a423459d45997, private MX 20261011-212056-aeaf1a5c, product 0.2.13, artifact e933bb08a2128614d8136dc35ced23a5f482609f955eb6487f2a6910bb0c19d7, selected/running. Source and ordinary Node 24.19.0 each pass 232/232 across 34 files; guarded update and 21,767 installed inventory entries pass. Original `/context` preserves Chat, recorded arguments and scoped deferred text consumption. All eleven histories/queue identities and prior original prefixes are preserved with six classified title/lifecycle appends and their index/counter updates. Supplier licences/CSS/dependencies/native/model/speech settings remain preserved; full migration/live/privacy/public packaging/platform gates stay open.

[Original Context slash dialog](DSH-GUI-ON-PI.md#original-context-slash-dialog--october-11-follow-up) restores `/context` as the original compact dialog over Chat. Inspection admits no action or inference; the full Context tab remains available. This does not establish complete supplier plugin parity.

[Installed recorded-format qualification](DSH-GUI-ON-PI.md#installed-recorded-format-qualification--october-11) maps Anthropic, Responses and Gemini snapshots into the unchanged original Context dashboard, with exact request-local IDs, ordered fragments and explicit unavailable/opaque data. Runtime f5ff7be4d346213ef0b8dc463072261196b8c440 is selected/running in private MX release 20261011-205518-9903c1a4, product 0.2.13, artifact c6727cc06f6119aa6dc633df97b1371e191559616c33d3a3a1604b483ecd2803. Source and ordinary bundled Node 24.19.0 each pass 227/227 across 32 files; guarded immutable adoption and 21,763 inventory entries pass after GUI reads. Eleven displayed histories/queue identities and all prior original bytes are preserved, with six explicitly classified lifecycle/title appends and their counter/index updates. Synthetic new-API execution and retained installed Qwen inspection remain separate; no new owner inference/tool action occurs. Supplier/CSS/licence/dependency and model/speech settings are unchanged. Complete migration/live-provider/privacy/public packaging/platform gates stay open.

[Earlier-request qualification](DSH-GUI-ON-PI.md#installed-earlier-request-qualification--october-11) connects the original dropdown to explicit metadata paging and a bounded older-body read without fake chart bars or borrowed contents. Runtime dd478b51c7bf4f145051185b4cc3f00d11f1d258 is selected/running in private MX release 20261011-203308-c2b28497, product 0.2.13, artifact e25b512f420703de41951e7fcb60d1c4700f84f49b6c8379aaee7d1a78cbafa1. Source and ordinary bundled Node 24.19.0 each pass 217/217 across 30 files; guarded immutable adoption and 21,761 inventory entries pass after GUI reads. All eleven histories and queue identities are preserved with no new admissions/provider requests/tools. Synthetic saved-data paging and installed retained Qwen-record inspection are separate evidence. Apache-2.0 originals/CSS/licences remain preserved with five marked adaptations; DSH MIT sources/dependencies and model/speech configuration are unchanged. Full migration/privacy/public packaging/platform gates remain open.

[Context argument qualification](DSH-GUI-ON-PI.md#installed-context-argument-qualification--october-11) restores exact provider-call arguments in the original dashboard. Source/ordinary 210/210 and private MX selection 1bc4560 / 20261011-195826-1738f137 are qualified separately from full migration/platform acceptance; all eleven histories are preserved. Synthetic fresh-Host execution and installed retained Qwen-record reads start no replay. Supplier/CSS/licences/dependencies and the single Pi owner are unchanged; all remaining context/migration/public packaging gates stay open.

[Original Settings qualification](DSH-GUI-ON-PI.md#final-installed-settings-qualification--october-11) records the copied MIT shell, scoped Pi handlers and corrected empty-MCP focus. Source, ordinary and installed evidence remain distinct; full Harness/migration/public packaging/platform gates stay open, with further platforms deferred for MX feedback.

[Installed original question controls](PI-QUESTIONS.md#installed-mx-qualification--october-11) now qualify countdown/Take time/engagement/focus with source and ordinary 203/203, preserved eleven histories and exact MX selection 65b0a49 / 20261011-184609-8cac1bd0. Live-provider questions and every complete Harness/migration gate remain open.

[Original question controls](PI-QUESTIONS.md) connect countdown, Take time, editing/focus leases and scoped cancellation through the existing public Pi owner. Source/ordinary/installed scopes remain separate; original GUI and complete Harness/migration gates remain open.

[Installed original Compact](PI-COMPACTION.md#final-installed-qualification--october-11) now qualifies the original command/recorded SDK operation and honest dashboard markers on MX (64d0d4b, 20261011-180640-ae7c817e). Source and ordinary each pass 197/197; installed controls/provider-free refusal and preserved histories are verified. Successful live Qwen summary, complete command and all full delivery gates remain open.

October 11 Compact follow-up: [manual Pi compaction](PI-COMPACTION.md) binds the original DSH row/bare command to the sole public SDK owner, with private no-replay receipts, scoped Stop/unknown acknowledgement and recorded summary requests. Source 195/195 passes; ordinary/installed qualification follows separately. All full Harness/migration gates remain open.


October 11 interface correction: [the original public DSH GUI](DSH-GUI-ON-PI.md) now replaces the custom standalone default. The actual copied React components/CSS bind to the same Pi Host; the previous interface remains at /inspection for advanced retained controls. No DSH owner/analytics runtime is transplanted. Original workspace and session menus/dialogs (Pin, Rename, Fork, Archive, Undo, restore and explicit Stop-and-archive) are bound to private revisioned Pi metadata and existing scoped cancellation. Original attachment picker/cards/drop rail and image viewers now use public DSH storage/codec modules behind private Pi receipts and supported SDK image input; queued references survive Stop/restart without replay. The source record, exact bindings, qualification scope and remaining gaps are documented in that guide; the complete migration goal remains active.

Current owner priority: [MX Linux first, with a separate installed preview](MX-HARNESS-PREVIEW.md). Further Windows, macOS and other-distro implementation is deferred until feedback and refinement. The complete migration remains the longer-term scope.


October 11 jobs follow-up: [background jobs and delegation](PI-JOBS.md) add exact-parent durable receipts, real bounded SDK children and commands, root/nested tool grants, scoped approvals/Stop, unknown restart recovery and saved one-time usage attribution. This advances the combined P1 requirement; desktop-specialist consolidation, live services and every accepted P0/P1/platform/installed gate remain required.


[The Goal tab and persistent continuation](PI-GOALS.md) expose strict branch state, phase, process-local activation, admitted round limits and operator controls. Continuation stays in the existing Pi owner/queue; scoped cold inspection loads no owner. General jobs/delegation and full migration gates remain open.

The [October 11 planning candidate](PI-PLANNING.md) adds public-SDK plan tools and a read-only Plan view on the existing Pi owner. The full delivery gates below remain required, including general goals, background jobs and delegation.


Latest qualified implementation **`3e278de5f7fad42fed95715aed667d166a146f60`**: 775 source cases/773 passes/two optional skips, 153 stable bundled-stage passes, plus all three current recovery cases in source and stage after the portable test-preload correction; zero failures. [The recovery handoff](AGENT-HANDOFF.md#october-11-pending-mcp-reload-recovery-checkpoint) records unchanged Python baseline scope, verified defects, exact cleanup and every remaining migration/platform/live/installed gate.

[Pending MCP reload recovery](MCP-TRANSPORT.md#pending-mcp-reload-recovery) qualifies a public loader rejection before a replacement runner exists. Bounded observed external names permit explicit same-owner repair without claiming a live catalog. Partial configuration refuses direct/queued admission and resume before queue mutation; refreshed registration errors stay partial rather than producing applied receipts. Live services, other catastrophic boundaries and every accepted migration/platform/installed gate remain binding.

Prior call-linkage implementation **`eb6ecc85b63074233cf8a789f26d2a892a76fec4`**: 772 source Node cases/770 passes/two optional skips; 150 stable ordinary bundled-stage passes; 872 Native Python cases/835 passes/37 skips; all zero failures. [The October 11 handoff](AGENT-HANDOFF.md#october-11-exact-mcp-call-linkage-and-coherent-catalog-checkpoint) records exact managed MCP identities, the reproduced/fixed catalog race, unchanged dependencies/notices, cleanup, prior failures and the complete remaining requirements. This source/staged checkpoint does not qualify installed or representative live acceptance.

# Augmentor Harness — implementation and qualification

[Exact managed MCP call linkage](MCP-TRANSPORT.md#exact-managed-tool-call-linkage) now connects actual root/nested SDK calls, Host/model observations, transport requests and pre-hook native originals through immutable operation identities. Reused IDs, late replies and unknown parents remain explicit. [Coherent operator snapshots](MCP-TRANSPORT.md#coherent-operator-catalog-snapshots) fix a reproduced Native catalog/receipt race without moving controls. Full global provenance, live health/services and every migration/platform/installed gate remain binding.

The [observed MCP connection lifecycle](MCP-TRANSPORT.md#observed-connection-lifecycle) adds safe native metadata, current-versus-saved generations and explicit append gaps to the existing Native/Harness evidence display. [Token-provider failure qualification](MCP-TRANSPORT.md#token-provider-failure-before-an-http-attempt) protects admitted receipts before typed tool sign-in closes a client and sanitizes generic errors; public background GET behavior is qualified separately. The shared Node runtime and common Python Qt dialog serve Linux/macOS without OS adapter changes. Physical platforms, live services, full health and the accepted migration gates remain open.

The [revisioned MCP configuration follow-up](MCP-TRANSPORT.md#revisioned-operator-configuration) adds Native/Harness enable/disable, exposure and private JSON profile editing. Public registration validation precedes atomic revision-checked persistence; all loaded Native owners process live registrations through the same sessions. Safe no-replay receipts distinguish saved/partial/unknown outcomes. The [existing-session option lifecycle](MCP-TRANSPORT.md#existing-session-mcp-options) now applies log retention/automatic codemode changes through public idle session reload, with safe receipts and explicit partial-failure recovery. Full structured health, live services and the complete migration gates remain open.

The [explicit MCP management follow-up](MCP-TRANSPORT.md#explicit-operator-management) connects Native Settings and Harness controls to the existing Pi SDK command handler. Private no-replay receipts, transient operator-only authorization links, pasted redirects, cancellation/lease settlement and restart recovery are qualified with actual SDK/Qt/Chromium fixtures. A reproduced metadata-refresh close race is corrected without relaxing the failed-tool no-resend guard. Live accounts/services, additional manager/configuration controls and the full migration gates remain open.

The [recorded MCP authorization follow-up](MCP-TRANSPORT.md#recorded-authorization-requirements) retains sign-in requirements after caller timeout/cancellation through private native metadata and loaded inspection. Public request-ID tracking protects tool and resource receipts across authorization boundaries, refuses new tools before dispatch during drain and preserves cancellation. Failed saves are explicit gaps. Cold SDK restoration is qualified with synthetic providers; the management follow-up extends the control/fixture scope while live credentials/services and full migration acceptance remain open.

The historical [initial MCP authorization-drain checkpoint](AGENT-HANDOFF.md#october-11-mcp-authorization-and-context-pointer-checkpoint) preserves delayed tool receipts before delivering typed SDK sign-in errors, sanitizes generic refresh failures and qualifies cancellation/timeout/close controls. Its post-timeout reporting and metadata/GET/admission gaps are extended by the current recorded-authorization follow-up above. Actual public-SDK parallel fixtures remain separate from Native's unchanged sequential owner; live OAuth and full migration acceptance remain open.

The owner authorized building the accepted [Pi migration](AUGMENTOR-HARNESS-MIGRATION.md) on 10 October 2026. The implementation branch is `feat/augmentor-harness`, based on canonical main `79784a5687b73234b9524e7a48e91f01306f73c9`. The older dirty checkout and historical private repositories remain intact. This is an incremental source candidate. Existing installed applications, selected releases, model settings, speech services and conversations have not been migrated.

## Available in this candidate

`apps/harness` is an authenticated local web interface named **Augmentor Harness**. It connects to the existing `packages/runtime` Pi owner. It does not run another agent loop. Chat renders provider-supplied reasoning and answers. The Trajectory view shows ordered request/tool/turn observations, recorded timings, indexed retained-metadata search and interval focus. Context shows the effective structured provider input after registered payload transformations, including system/messages/tool declarations and retained inline images. Parsed provider events are available in Trajectory when the provider exposes them through the supported SDK hook. Context displays the associated SDK usage against the model's declared capacity, API, thinking level and managed permission/tool-budget policy.

Context also exposes [recorded composition boundaries](#recorded-context-composition-boundaries): run preparation, aggregate message changes, converted SDK context, provider hooks and the managed memory return. Loaded resources are explicitly distinguished from observed consumption. Complete source attribution remains unavailable.

Context's [saved-original search](#saved-pi-and-raw-display-original-search) covers the selected Pi ancestry, every branch in the managed Pi file, and raw display events, with signed continuation and hash-guarded excerpts. This works independently of diagnostic capture and preserves originals.

Standalone Pi Native and Browser can open a **read-only conversation inspector** in a browser. Native uses the three-dot menu → Trajectory & Context; Browser uses Settings → Models → Trajectory & Context. It opens Trajectory for the current conversation and provides the same Chat/Trajectory/Context presentation. [The scoped-inspection record](#native-and-browser-conversation-inspection) describes its separate authority, qualification and remaining inspection work.

The timeline projection is selected public DSH MIT source at `d743267388641bc76f17c45ce8b4c231aed1d32c`. The [source record and original license](../packages/harness-ui/vendor/dsh/SOURCE.md) identify its adaptations. Compiled distributions carry that notice under `dist/harness-ui/vendor/dsh`. The surrounding interface and product adapters are Augmentor-authored and retain `LicenseRef-Augmentor-MIT-Resale-1.0`; their license must not be described as unrestricted MIT. No DSH session/backend loop is copied.

The three root Pi packages are pinned to published **1.1.0**. Their SDK session owns execution, native history, cancellation, compaction and exact branching. The desktop specialist now composes the supported `finishTurn` hook. Browser sessions retain their restricted tool policy. Shared prompts, memory bindings and other product integrations retain their existing owners.

## Open and inspect

First build the source with `npm ci --ignore-scripts` and `npm run build`. Development must use an isolated, explicitly configured profile. Set `AUGMENTOR_PI_CONFIG`, `AUGMENTOR_PI_STATE`, `AUGMENTOR_SHARED_DATA` and `AUGMENTOR_SHARED_STATE` to separate development folders; use the existing model setup contract to configure that profile. Do not point development at the owner's installed state or change local model context, GPU placement or speech settings.

Run `npm start` with that environment. In a second terminal using the same profile, run `npm run harness`. It asks the already-running owner for `harness.open` and opens its private link in the default browser. `--session ID` opens an existing conversation. `--print-url` explicitly prints the private link for manual opening. No launcher command submits a prompt or starts a second runtime. An older owner without this method must be stopped through its normal lifecycle before a tested replacement can own that profile.

For a synthetic demonstration, `npm run harness:proof` starts a temporary profile, a deterministic loopback provider and the real Pi runtime. Its stdout identifies an ephemeral fixture URL. The fixture model reads `note.txt` through the actual Pi tool loop and clearly labels its answer as a test. Ctrl+C removes this fixture's temporary state. This proof does not use private prompts, production providers, microphones or installed application state.

The interface exposes available configured models; a missing selection does not silently choose a provider. New conversations require a working folder. Narrow windows expose conversation/history controls through **Conversations**. The existing Native and Browser layouts remain available; their standalone inspection entry points are qualified below. Embedded entry points remain required.

Harness Chat now places **Branch** beside Copy on persisted replies and **Edit** on the latest human input. Branch opens an exact native child without inference. Edit loads the original submitted words; Cancel restores the previous draft, and Send edit forks before that input and uses the ordinary durable queue. Earlier tool context remains, parents stay unchanged, and a steered correction retains earlier messages from its shared turn. Selected conversation identity survives tab reload; drafts remain in memory. Running/submitting actions are disabled. See [the Branch/Edit qualification below](#harness-branchedit-controls-and-steering-history) for failure boundaries and evidence.

**Prompt library** opens the existing shared editor without requiring an active conversation. It creates, renames, edits and deletes the same revisioned records used by Native and Browser. A saved `/name` inserts an editable draft on Enter, Tab or a completion click; a second Enter sends. Clipboard selection reads one snapshot. Shared improvement instructions are editable; Improve/Cancel/Undo uses one isolated, tool-free Pi draft request, qualified in the later prompt-improvement record. See [shared prompt qualification](#shared-prompt-library-and-editor).

## Observation and privacy contract

See [the observation store](../packages/observation/README.md) and [client protocol](PROTOCOL.md). Metadata capture is on during managed operation. Full request/tool/message diagnostic copies are **off by default**. **Save context history** enables future payload copies for that Pi profile. This switch neither reconstructs earlier requests nor deletes previously retained copies. Pi's ordinary native conversation history remains a separate private record.

Diagnostics live under `<Pi state>/observations` with mode-0700 directories and mode-0600 files. Retention defaults to 14 days and 512 MiB. Payloads expire before metadata under size pressure. Counters survive clear/expiry; a crash can leave a sequence gap but cannot reuse an acknowledged position. Incomplete journal tails and owned atomic-write leftovers are removed without executing work. A response reports missing, disabled, invalid, oversized or expired coverage honestly. Diagnostic clearing leaves native Pi history unchanged.

Known credential field names are redacted from retained structured bodies. Authorization headers are never observed by this adapter. Arbitrary user/tool content can contain secrets; the capture switch is not a guarantee of automatic content scrubbing. Payload chunks use UTF-8 byte cursors and complete characters. Large payload reads are bounded and do not reload the whole body for each chunk. Files cap at the smaller of 32 MiB and half the retention budget.

The request boundary is **provider payload after hooks**, verified against a synthetic provider's received object after two extension transformations. It is structured input, not a claim about exact HTTP bytes or every transport retry. Timings use monotonic differences within the producer process. SDK-normalized usage may contain zero defaults for unavailable provider fields; those fields are not independently verified measurements. Parsed provider events are captured after preceding stream hooks and before SDK normalization. Each managed request buffers at most 8 MiB of additional diagnostic event data; its `provider/stream` record reports observed/captured/dropped counts and complete, partial or disabled coverage. Bodies follow the same opt-in policy and known-field redaction rules as other captures. Custom adapters without request hooks report missing request correlation/timing; they never inherit the preceding request identity. This does not capture HTTP framing, headers or exact wire bytes. Exact context-source provenance, routed-policy explanation and separate retry-attempt capture remain gaps.

The context meter adds SDK input, cache-read and cache-write counts and compares that with declared model capacity. Output usage appears separately. A provider can omit usage fields and the SDK can normalize them to zero; the meter is therefore reported usage, not an independently tokenized count or capacity-enforcement guarantee.

Managed Pi settings explicitly disable install reporting, analytics and automatic cache warming. Cache warming is inference behavior rather than telemetry; disabling it prevents unsolicited warm-up inference in this managed profile. Model-network discovery is disabled. The runtime contract blocks external TCP attempts before imports and exercises configured loopback inference. This qualifies the pinned core in that synthetic environment; installed live services and separately approved extensions require their own destination inventory and network proof. European project roots do not establish data residence.

## Pi tool budgets and original evidence

The managed extension uses Pi 1.1.0's supported `turn_end` context-edit drafts, `SessionManager` projection and `refreshContext()` lifecycle. Before subsequent model requests, oversized text is reduced using an 8,192-code-point threshold, 4,096 head and 1,024 tail plus an original-entry recovery notice. Images, other non-text blocks and immutable original native entries remain. Binary-like text is withheld using the shared Augmentor evidence heuristic. Fresh `browser_snapshot`/`browser_tabs_list` text gets its first model step up to an aggregate 64,000-code-point allowance per boundary; binary evidence never qualifies. This is a per-result context budget, not a total-context cap or a display-journal limit.

The model's read-only `tool_result_excerpt` resolves original entry IDs only on the current conversation branch, with bounded 2,048-code-point excerpts and literal case-insensitive search. It cannot retrieve sibling/future entries or reintroduce binary-like text. [Retained HTTP MCP failures](MCP-TRANSPORT.md#agent-recovery-of-retained-http-bodies) are admitted through explicit body reads after metadata-only listing, with complete/partial/unavailable coverage and a transport request ID distinct from canonical agent tool IDs. **Trim saved tool context** applies the deterministic repair while idle, including after an owner restart without creating an SDK session or contacting a provider. Loaded owners refresh their context through the public SDK API. Originals are preserved; no tool is rerun. Existing oversized results are also repaired before loading the SDK owner. Current-format native history is qualified; old-format migration/backup and large-history costs still require cutover qualification. See [the context-budget contract](CONTEXT-BUDGET.md#pi-harness-port--october-10-candidate).

The follow-up below ports DSH's repeated/error/progress advisory checkpoints. The follow-up below also ports an action ledger and bounded response recovery. Live-provider and installed qualification remain migration gates under [task reliability](TASK-RELIABILITY.md).

## Transport and ownership

The HTTP server listens on `127.0.0.1`, with an ephemeral port and a random bearer token. Its private descriptor is `<Pi state>/harness.json`. The browser receives the token in a URL fragment, stores it only in that tab's session storage and removes the fragment from visible history. Never publish this descriptor or a real profile's link.

API requests require the bearer token and the expected Host and browser Origin. Static paths are fixed. CSP permits local scripts/styles and retained data images, forbids external connections and framing, and responses disable caching/referrers. This is a trusted local operator interface for its Pi profile. Its RPC allowlist excludes direct model configuration and shutdown. Browser/embedded scoped bridges do not receive this operator token.

A browser watch is tied to its conversation and client identity. Approvals/questions must match that watch. Concurrent `harness.open` calls reuse one server. The runtime binds its owned IPC socket before opening journals, so simultaneous fresh launches cannot both recover a profile. Ordinary IPC disconnect does not cancel a pending approval while a Harness watch still owns that conversation.

The live ring caps at 4,096 frames and 16 MiB, and each response stays within the 1 MiB transport limit. Loss is identified for the affected conversation; clients refresh durable history and recent observations without replaying actions. Stable display sequences suppress overlap between snapshots and live frames. The chat projection retains partial text and reasoning after Stop/restart, reports missing tool outcomes honestly, and periodically reconciles active status. Idle runtime shutdown has its own observation rather than impersonating a user Stop. The ledger renders a bounded visible row range, preserves visible button identities while scrolling and pairs tools by request/tool identity. Metadata pages use a derived byte-offset index. The search field scans retained metadata beyond the initial page and states that payload bodies are excluded. Native history indexing, payload/full-history search, owner-restart connection discovery and longer performance qualification remain required. Display paging has its own qualification below. See [indexed metadata qualification](#indexed-trajectory-metadata-and-search).

[Current MX readiness](HARNESS-MX-READINESS.md) supersedes the dated candidate-state
matrix below for current status. Full accepted scope remains binding; installed
review evidence, production Agent alignment and DSH retirement are distinct.

## Delivery gates

| Migration area | Candidate state | Remaining before its DSH workflow can move |
| --- | --- | --- |
| Chat, reasoning, Stop, native session history | Real SDK fixture contracts | Native/Browser rendering and representative live providers; complete interrupted/partial output behavior |
| Trajectory and effective context | Shared inspection client; post-hook payload, parsed provider stream, reported usage/policies and cold-read proof. Standalone Native/Browser open conversation-scoped read-only inspection through their existing menus; retained diagnostic and managed Pi/raw-display original literal searches have resumable coverage; native originals have indexed pages/guarded excerpts and canonical projection matches; Chat display pages preserve original compaction semantics | Complete causal provenance, cross-conversation/legacy/attachment search and representative performance, wider provider/retry coverage, embedded entry points and live-provider/platform/installed acceptance |
| Explicit model selection | Runtime validation, saved effort/manual override, explicit adaptive mappings and Harness settings/decision display | Live providers, virtual-to-physical routing qualification and embedded controls |
| Exact branch/edit | Production Native Qt Window/Controller, loaded Linux Chromium extension and Harness controls pass exact cutoff/tool context/unchanged parent checks, including original template submissions, saved child and steered-message display prefixes | Live memory cutoff, old-history compatibility and other platform/installed acceptance |
| Shared prompts | Shared service; Harness picker/editor, stable rename/delete, conflict-safe drafts and shared instruction settings pass actual Chromium/Native-client qualification. Ordinary/FIFO/steered input runs approved handlers, images, skills/templates with original submissions and handled/unknown receipts; standalone Native/Browser/Harness support isolated Improve/Cancel/Undo | Full command/resource controls and instruction composition provenance; loaded Native/Browser, other OS and installed prompt acceptance |
| Queue and responsive steering | Durable FIFO, identified correction and approved SDK input expansion pass actual-SDK/Qt/bridge fixtures; loaded Linux Chromium Steer/Remove/reload/Stop/resume passes with synthetic provider | Representative live providers, other OS/browser installations and platform/installed qualification; full prompt/command controls are a separate gate |
| Tool budgets and originals | Pi native context edits, retained originals, excerpts, idle repair, advisory reassessment and bounded action-aware response recovery pass actual-SDK fixtures | Rich display limits, authoritative integration job receipts and representative live/old-history acceptance |
| Memory | Existing Pi binding retained | Live banks, restart/branch scope, outage and capture controls across all intended surfaces |
| MCP | [Managed Native SDK binding](#managed-mcp-and-preserved-tool-originals) passes actual wire tests, including nested approvals/Stop/recovery and capture-off originals; [paired QuickJS rebuild](QUICKJS-ENGINE.md) passes normal staged codemode execution | Matching-head platform/package checks, OAuth UI, retry/auth/drop failures, Browser scope and representative existing live services/search |
| Voice/hands-free, wiki/web/metafolder, plans/jobs | DSH paths retained | Supported Pi extension binding and lifecycle/authorization qualification |
| Home, embedded profiles, mobile, multiple windows | Existing integrations preserved | Pi-specific negotiated capabilities and surface/platform parity |
| Packaging | Locked production inventory, staged runtime contracts and strict Linux native inventory | Complete release artifact, both OS package checks, installed qualification and promotion |

This matrix does not redefine the accepted migration as the first interface. P0/P1 requirements in the specification remain binding. DSH cannot be removed or Pi made default for an affected workflow until its gate passes. Passing a source build alone does not qualify an installed cutover.

## Evidence record

Browser verification used the real Pi 1.1.0 session with a synthetic SSE provider and an isolated temporary profile. At 1440×900 and 640×900, New conversation, Chat, reasoning, actual read execution, Trajectory tool payloads, Context and metadata search were inspected. A slow fixture stream was stopped and its partial text/reasoning remained after reload. Status reconciliation corrects a stale busy snapshot during cleanup. No browser warning/error was observed. Fixture screenshots live in ignored `outputs/harness-proof`; they are development evidence rather than release certification. The private launcher also returned the same owner's link without inference. The temporary browser tab, viewport override and fixture runtime were cleaned up.

Historical foundation qualification at `9519cebb665c94ed7ec7c85938309c1b49eb8ec4`, based on `79784a5`:

- Build, TypeScript, design/shader source checks, version consistency and diff whitespace pass.
- Full Node suite: **532 cases, 530 pass, 2 existing platform skips, 0 failures**. New contracts cover payload transformations, Unicode byte paging, retention/crash cleanup, session-specific event loss, private transport, stable display projection and simultaneous fresh owner startup.
- Full Python/Qt suite: **858 cases, 821 pass, 37 platform skips, 0 failures** using an isolated PySide6 Essentials/shiboken 6.8.2.1 test environment. Platform skips do not establish Windows/Mac physical acceptance.
- Staged production tree: **35 runtime/ownership/ws cases pass** with its own pinned Node 24.19.0, no development dependencies, terminal helpers or codemode native assets. The Host runs with staged files and working directory; test drivers remain in source. This is a staged runtime proof, not a complete installed bundle.
- Locked production license inventory: **126 package instances**. Strict Linux native scan records exactly Node 24.19.0, esbuild 0.28.2 and reviewed Photon 0.3.4.
- Private speech-source boundary passes for the available canonical branch history and tracked files. New files are independently authored or selected public DSH source.

Initial failures and repairs remain part of the evidence: the first broad run lacked QtTest; an obsolete display-argument assertion was replaced with separate payload/display-policy checks; the network recorder initially stored a port as text and now normalizes it; strict packaging exposed deduplicated dependency paths and unused Pi terminal binaries. The first Python run had one synthetic dictation failure because its interpreter shebang contained the workspace's spaces. Running the same isolated environment through a temporary path without spaces passed all 22 dictation cases and the complete suite; no dictation product code or installed speech state changed. At that foundation head, hosted Debian/source/native, Linux installed-package and Browser-package checks, Mac 14/26 bundles, Windows x64/ARM64 desktop and shared Qt checks pass. Its Windows ARM64 Handy component also passes; the downstream Windows x64/ARM64 native-runtime qualification was still running at the follow-up checkpoint. Newer source requires fresh matching checks. These are hosted source/package contracts, not physical device or installed-owner acceptance.

The production stage preserves the rebuilt Photon module and excludes unused standalone Pi bundles/examples. Dependency paths are resolved through the active SDK rather than assuming a nested or root copy; production and development npm layouts can differ. Esbuild 0.28.2 uses Go 1.26.5; exact license sources are recorded in `licenses/catalog.json`. Pi 1.1.0's terminal native keyboard/clipboard directory is excluded because Augmentor owns Qt/browser input and the upstream loader handles absence. The foundation initially excluded all `quickjs-wasi` 3.6.2 native assets. The later managed MCP binding and [paired minimal QuickJS source rebuild](QUICKJS-ENGINE.md) supersede that engine exclusion; five optional WASM extensions remain excluded. Registry provenance names source `5a7a0eeda87c99542f8cf3095b6d61ecfa755977`; inspecting that record alone is not signature verification or reproducible-build evidence. The QuickJS guide records the rebuild's exact source/tool inputs, distinct executable hash, repeat-build and normal-stage evidence.


### Provider-stream and tool-budget follow-up

The provider/budget follow-up is commit `0b17d1f7d3971072b6cd0c342262e640452b0671` on `feat/augmentor-harness`, building upon `9519ceb` and published in [draft PR #45](https://github.com/ManoloRemiddi/augmentor-agent/pull/45). No release is selected, activated or merged by this work.

- Full Node suite: **541 cases, 539 pass, 2 existing platform skips, 0 failures**. Parsed-stream fixtures compare recorded objects with every SSE object actually emitted by the synthetic provider, compose/restore prior handlers, test immutable/redacted capture, explicit size loss and missing custom-provider correlation. Tool-budget contracts cover Unicode offsets, literal search, images, binary protection, prior context edits, fresh-browser limits and branch isolation.
- Staged production runtime: **36 runtime/ownership/ws cases pass** using staged Host/config/adapters and staged Node 24.19.0. The actual SDK receives a bounded second request, retrieves omitted original text, preserves prior extension drafts and repairs context while idle and after restart without extra inference or tool calls. The complete Python/Qt foundation result above remains the unchanged-native evidence; this follow-up changes no Python/native implementation.
- Browser inspection shows associated usage/capacity, API/thinking/permission/tool-budget details, idle repair and parsed stream payloads. Clicking an overscan trajectory row exposed a detached-button bug; visible buttons now retain identity through scroll redraw, and the same scrolled provider record opens successfully. No warning/error appeared. The synthetic profile/tab were cleaned up; ignored screenshots are `context-usage.jpg` and `provider-stream.jpg`.
- Build/type/design/version and diff checks pass. The full Node rerun initially selected the system Python without QtTest and failed four actual-Qt fixtures; selecting the already isolated Qt interpreter through `AUGMENTOR_PYTHON` passed all cases without product changes. The tracked/history private-source guard passes. Hosted matching-head package checks remain separate from local runtime proof and must finish before merge/release qualification.


### Advisory reassessment and Home build correction

`packages/runtime/src/reassessment.ts` reuses the shared Augmentor error/binary heuristics and reassessment wording through Pi's public lifecycle. It observes finalized top-level results at `turn_end`. The bounded-recovery follow-up corrects argument sampling to the public `tool_result` input after preparation/transformation; the earlier `tool_execution_start` sample was only a proposal. It skips nested double counting, aborted/error boundaries, context-edit replacements and replayed history. Three identical outputs for canonical arguments, three recognized failures among the last eight results and eight completed calls produce advisory checkpoints once for their respective condition per SDK run. Changed output resets its consecutive count. Binary-like evidence also prompts appropriate decoding. State resets at run start and final settlement.

The checkpoint is a native `custom_message` with `customType: augmentor-reassessment`, `display: false` and explicit advisory authority. It preserves preceding boundary drafts and never sets `continue`; normal tool-loop continuation remains the SDK's decision. It grants no permission, cannot authorize uncertain retries, does not stop requested polling/long work, and is not presented as a new human prompt or ingested as conversational memory. Trajectory receives metadata-only `execution/checkpoint` reasons/counts; the effective provider context shows the native advice. This is not the missing action-aware recovery port.

Local qualification: the full Node suite has **545 cases, 543 pass, 2 existing platform skips, 0 failures**. The staged production runtime has **37 passing cases**. Actual Pi loops continue after three repeated diagnostic errors and eight distinct results, receive one associated checkpoint, retain original results and produce the final response with exactly the expected four/nine requests. A preceding result hook transforms deliberately distinct raw outputs into identical final evidence; reassessment uses the final evidence. Unit checks cover changed output/arguments, mixed diagnostic errors inside successful results, Unicode/ANSI/binary output, nested exclusion, cancellation, resets and prior-draft preservation. Native/Python implementation is unchanged; previous exact-head native evidence remains historical.

Hosted `0b17d1f` Home tests passed but its Docker TypeScript build failed because the curated build context omitted the newly shared evidence helper/declaration. Docker now includes those exact public helper files and their pure message dependency in build/runtime context. It does not mount a DSH context service or change Home's existing engine. Home dependency/test setup remains its own locked manifest. All 30 Home tests, the corrected final Docker image and its isolated packaged prompt-library call pass locally; fresh hosted matching-head gates remain required. The exact image and scope are recorded under [Home](HOME.md#harness-helper-build-closure--october-10).

### Bounded recovery and startup cancellation

The source slice is commit `46519d736145a155dca397e4be17e3a2aba12817` on `feat/augmentor-harness`, based on `19e272f74cd4bffd1bfead06aca2e628d24aab43`, and implements [bounded Pi execution recovery](BOUNDED-EXECUTION-RECOVERY.md#pi-harness-port--october-10-candidate). Implementation and qualification are published together in [draft PR #45](https://github.com/ManoloRemiddi/augmentor-agent/pull/45). DSH remains available and the release is not promoted.

The same SDK owner can recover empty or truncated responses with two shared attempts, 8192-or-smaller output ceilings, 64 further requests and ten-minute admission. The action guard allows inspection but refuses duplicate changes or new changes while a prior outcome is uncertain/running/waiting. Raw execution outcomes precede result transforms; trusted registered-tool receipts can settle a background job. Proposed `tool/start` records now explicitly identify their pre-validation boundary; `tool/dispatch` captures prepared/transformed arguments after policy checks, with payloads only under the existing opt-in rule. Advisory reassessment now samples these actual arguments through `tool_result`, correcting its earlier proposal sample.

Stop now marks the turn before awaiting shared services. A delayed SDK preparation or payload hook cannot start inference after cancellation, and late tool hooks cannot dispatch. This corrects a real startup race exposed by the prior hosted concurrent-Stop failure. Final observations distinguish response production, tool handoff, cancellation, error and incomplete recovery. Harness, Native and Browser retain notices as status records; established layouts are preserved.

Qualification of implementation source `46519d736145a155dca397e4be17e3a2aba12817` (the subsequent checkpoint edits documentation only):

- Full Node: **560 cases, 558 pass, 2 existing platform skips, 0 failures** using the isolated Qt interpreter. Actual SDK fixtures cover empty/reasoning-only and mixed truncation, truncated proposals that never dispatch, exact duplicate denial, partial failures with permitted reads, concluding tools, trusted background receipts, context-overflow compaction without repeated mutation, smaller/wide caps, payload-extension cap overrides, streaming Stop, preparation Stop, fresh-turn budget reset and cold history without replay. Hook/clock tests qualify admission limits, parallel reservations, raw errors hidden by display hooks, previous policy decisions, contract failures, unresolved history, warnings and restoration ownership.
- Full Python/Qt: **859 cases, 822 pass, 37 platform skips, 0 failures**, using the same isolated PySide6 Essentials/shiboken 6.8.2.1 environment through a temporary path without spaces. All **12** focused real-Qt reply-completion cases pass, including Pi notice visibility after replay. This is offscreen widget/platform logic evidence, not installed or physical device acceptance.
- Browser suite: **104 cases pass**, including status records across live delivery/replay. The initial focused attempt lacked its separate `jsdom` test dependencies; installing the existing locked test manifest resolved setup without dependency or product changes.
- Staged production runtime: **39 runtime/ownership/ws cases pass** using staged Host/config/adapters and bundled Node 24.19.0. This slice adds no dependency or native binary; the earlier reviewed 126-package/license and native inventory remain the packaging baseline.
- GUI proof uses the real Pi session with an isolated synthetic provider. Exhausted recovery retains its notice after reload and explicitly reopening the saved conversation; successful recovery shows its public answer and `response-produced` ledger state. Trajectory shows recovery and applied-limit metadata. No console warning/error appeared. Ignored screenshots are `recovery-incomplete.jpg`, `recovery-answer.jpg` and `recovery-state.jpg`; the temporary tab/runtime/profile were removed.
- Build/design/type/version and whitespace checks pass. The tracked/history private speech-source boundary passes for this committed branch. Home implementation/package closure is unchanged from the preceding slice; its previous evidence remains separately scoped.

Initial fixture corrections are retained: the endpoint uses `max_completion_tokens`, so the cap assertion now handles both OpenAI field variants; concluding tools use the supported raw `terminate` result, rather than an ignored `tool_result` hook field. The overflow fixture first creates a distinct older completed turn and supplies an explicit synthetic compaction summary; it does not infer live summarization fidelity. A successful empty provider stop is a recovery trigger, not a provider error.

At the preceding exact source `19e272f`, Mac 14/26 bundles, Windows x64/ARM64 desktop, Handy components, Home and source-boundary checks passed. Its [Debian run](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38049428620) failed on shared-memory cold startup and concurrent Stop, so installed/Browser package jobs were skipped. The Stop race is repaired above. The memory restart fixture now waits for its own old process to exit after endpoint removal, because socket removal alone does not prove ownership-lock release. The full integration suite passes locally; fresh matching-head hosted qualification remains required. This does not establish the sole cause of the prior service-start failure.

Remaining full-migration gates include queues/steering, adaptive settings/routing and context-source provenance, inspection entry points, full prompt/branch controls, integration receipt bindings, memory/voice/MCP/Home/mobile/platform acceptance, indexed history and complete release/installed qualification. The action guard is per turn and syntactic; it cannot identify semantically equivalent commands or verify user acceptance criteria. An unknown provider schema reports limited cap coverage. Source and synthetic tests do not authorize DSH retirement.


The inspection follow-up is implementation source `42201ce3e8981b1fae6be34388bc21227f77a4c5` and removes inherited request IDs from turn-scoped `execution/*` records. Each `model/request.policies.execution.requestLimit` now carries its own post-transform cap, fields and coverage; the actual-SDK fixture checks both association and omitted stale IDs. Hook disposal follows reverse composition order, restoring the observer before the execution wrapper. This changes correlation/lifecycle metadata and leaves the recovery bounds, UI and dependencies intact. Build/type/version/whitespace and source-boundary checks pass; the full Node suite again has 560 cases, 558 pass and 2 platform skips, and all 39 staged runtime cases pass. Native/Browser implementation and dependency files are unchanged, so their preceding scoped evidence remains applicable. Fresh matching-head hosted gates remain required.


## Model context after an interrupted response — October 17

An actual original-GUI/Qwen probe of sealed **b1edf4d2** exposes a semantic
continuation gap. Send, Queue, expand, Steer and Stop work; cold reopening keeps
the waiting input paused. Explicit Resume delivers the new request once and its
read succeeds. The model then returns to the earlier interrupted numbered-list
task instead of answering the new request. Captured effective provider bodies
contain the new user input and correct tool result, but omit the aborted
assistant response and carry no interruption explanation. An additional actual
GUI Stop bounds that response. This is a retained failing live case, distinct
from the preceding passing API sample below.

The candidate adds a per-turn context note through Pi's public
`before_agent_start` hook. Before admission, execution reads the **selected native
ancestry**, skipping non-message entries and trailing tool results. Only a most
recent assistant with typed `stopReason: aborted` enables the note. A later user
or completed/error/truncated/tool-use assistant boundary does not. Quoted prose
and arbitrary custom entries cannot manufacture interruption evidence.

The note preserves the existing system prompt and explains that the interrupted
task is historical, and the newest accepted request controls what to do next.
An explicit request to continue remains allowed. Confirmed tool results remain
evidence; interruption does not establish failure, rollback or permission to
repeat uncertain changes. It neither removes old input nor edits native history.
The SDK retains the turn-specific system prompt across tool steps and resets it
at the next prompt. `execution/interrupted-context` records the observed source
boundary and limited authority without private prompt text or identifiers.
This note improves context; it does not enforce semantic model compliance or
replace existing tool/permission/recovery guards.

The shared implementation adds no OS adapter, dependency, model setting or GUI
change. Unit controls cover typed evidence, trailing results, later boundaries,
explicit continuation wording and lifecycle/reset. The actual Host/SDK case
stops a streamed response, cold-opens without inference, checks the next provider
body before/after a real tool result, then verifies the note is absent from a
later completed turn and original native bytes remain a prefix. The common
Linux/macOS/Windows SDK workflow now runs execution tests directly; hosted and
physical platform acceptance remain separate.

[Qualification](../release/harness-interrupted-context-qualification-20261017.json)
now verifies implementation **ee80c054444cdc46c78544cb7ef927f3e3ef283f** in source,
fresh ordinary and exact sealed **20261017-071945-90183f89**: each passes
**229 Node / 41 Python** cases across 23 Node files/five Chromium files, two
workers/no skips. All **1,120 compiled inputs** match; the **24,693-input** seal
verifies after testing. The rebuilt GUI bundles differ only in temporary
spreadsheet overlay comments and the derived chunk name/import; read-only
comparison maps those two build details and confirms equal JavaScript bodies.
Actual qualified bytes remain untouched. The external licence-test wrapper needs
the selected public goal-fold TS input separately from compiled application code;
its first missing-fixture failure and complete corrected rerun are retained.

The original GUI/Qwen rerun uses the same prompts and actual pointer/typing
controls. Five authored inputs cover two cases; all eight mutations originate in
the page (**five Send/Queue, one Steer, one Stop, one Resume**). Same-turn
correction/next-turn follow-up, paused cold open, one-time explicit resume and two
read results pass, with zero browser/HTTP/runtime errors. Qwen gives the requested
short resumed answer; captured effective provider bodies contain the note before
and after its read. This is bounded live evidence, not guaranteed semantic
compliance across every request or provider. Earlier row-label/selector driver
failures remain separate from the actual old-build answer failure.

Both actual **main and pilot reviews now run ee80c054 /
20261017-071945-90183f89**, artifact
**cf4d535a32def99758efcee6a609551e0ecaf9410d49f9cbf6a53971b307a77c**.
Idle-only adoption verifies shared SQLite/pre-shutdown/full cold backups
(**418 regular files**) and installed-opener startup. Four conversations and all
36 original authoritative prefixes remain; only eight typed close and 36 typed
new-connection metadata entries append. Twelve prompts, nineteen captured memory
records, processing/engine settings, queues, original menus and earlier selections
stay exact. Registry revision is fourteen. Both actual Plugins panels retain
usable overview switches and collapsed advanced/technical details, with no
browser errors, private profile reads, settings or agent actions. Warm installed
opens retain the same new owners. Qwen configuration/unit/PID and other GPU/voice
states remain unchanged. No owner model request or further real migration occurs.

Matching-head hosted/physical acceptance remains separate. Voice, later OS rollout,
owner pilot feedback and further backed-up project migration remain deferred.

## Live Qwen queue, steering and Stop — October 17

The exact sealed MX application **b1edf4d2 / 20261017-061143-d0c0fc29** now
passes two actual-Qwen control cases in a newly authored, read-only temporary
project. Five human inputs are admitted across four Host turns; two read tools
succeed, with no agent file changes or runtime errors. One existing provider
definition is copied into otherwise empty private state. No owner conversations,
prompt library, memory or project data enters the probe. The running model and
saved context/concurrency/precision remain unchanged.

The reproducible control sequence is:

1. Create an isolated conversation and admit a long, tool-free numbered response.
   Wait for actual text/reasoning chunks, then queue a short correction and a
   separate request to read an independently authored marker file.
2. Read `session.queue`. Reject a stale `expectedTurnId` through
   `session.updateQueue` without changing the revision; promote the correction
   using the observed active turn. Verify the original assistant ends `aborted`,
   the correction appears exactly once in that same turn and its answer is saved.
   The ordinary follow-up must run in the next turn, read the marker once and
   return it. Repeating the completed correction's original request identity
   returns its duplicate receipt without a native/display append or model turn.
3. In a separate conversation, wait for live chunks, queue another marker read
   and call `session.cancel`. Verify the active generation ends `aborted` while
   the undelivered read remains **Paused**, with no tool dispatch.
4. Gracefully close the temporary Host, reopen that same private profile, and
   read its history and queue. Native bytes and turn count remain unchanged;
   the waiting input stays paused. Only explicit `session.continueQueue` admits
   it, once, with one successful read and the expected marker in the answer.

Observed correction delivery is **29 ms** and Stop settlement **48 ms** in this
run. These measure saved user-message delivery and Stop-to-idle respectively,
not complete answer latency or a general performance guarantee. Saved native
and display evidence records two interrupted assistants, seven total assistant
messages, five user messages and two successful tool results. Both test Hosts
close gracefully; no test companion remains to retire. Private logs/profiles
are retained locally; only aggregate counts and hashes are published in the
[qualification record](../release/harness-live-queue-qualification-20261017.json).

This is actual Host/SDK/provider evidence using RPC controls. Physical GUI input,
loaded Browser extension delivery and interruptions during already executing
tools remain separate from this probe. The existing controlled-provider tests
still cover the latter boundaries. Both owner review PIDs/all 36 protected file
sets, shared rows, registry twelve, menu assets/selections, both seals and
Qwen/GPU/voice settings verify unchanged afterward. No application update or
additional real project migration follows. Owner pilot feedback and the other
accepted requirements remain open; voice/later operating systems stay deferred.

## Durable prompt queue — October 10 source candidate

The product owns waiting inputs in a private, durable queue, and the same Pi `AgentSession.prompt` owns each admitted turn. No parallel agent loop or second SDK session is introduced. Text, stable request ID and fingerprint are persisted before dispatch. Each waiting prompt is admitted once in FIFO order; removal acts on its existing ID. Completed receipts retain their ID/fingerprint while discarding prompt text. A duplicate RPC with the same input returns its receipt; changing the input under the same ID fails. The queue bounds 100 waiting/visible rows and 512 KiB of serialized waiting/visible state. IDs are not recycled after that bound or after completion.

Native and Browser reuse their established queue row above the composer, with immediate clearing, ordered rapid submission, failure-text retention and delivered-user-message correlation. Pi's capability is negotiated from the host. The local Harness uses the same product semantics and a presentation module adapted from Augmentor's public Browser queue. Stop synchronously persists pause before awaiting helpers or aborting the current SDK turn. Ordinary waiting prompts resume automatically only after a successful preceding turn. Error, bounded-recovery exhaustion, Stop and cold restart leave waiting work paused. An explicit idle Send resumes older waiting inputs before the new input; the Harness also provides Continue queued prompts. Reconnect alone cannot resume work. Native/Browser/Harness ignore older queue revisions and scope frames to their selected conversation.

A process death during dispatch/execution converts that receipt to unknown; the original input is never automatically repeated. The receipt remains visible even when its user-message delivery had been confirmed. Remove and Steer are unavailable. **Keep interrupted** explicitly acknowledges the receipt without retrying it, verifying an external outcome or resuming waiting work; its honest notice is saved. The owner must inspect and resolve uncertain external actions before continuing. This acknowledgment is not semantic action reconciliation or proof of success. Legacy protocol calls without queue mode retain busy rejection; explicit queue mode supports concurrent admission, not concurrent execution.

This historical queue-only slice advertised **queue true, steering false**. Selective removal and stable IDs are absent from the pinned SDK's public string queue, so that queue is not used as the product ledger. The responsive steering follow-up below supplies generation supersession and active tool boundaries. The combined queue/steering P0 gate remains open. Windows file writes synchronize the file and use atomic replace; POSIX also synchronizes the parent directory and checks private ownership/modes. Windows profile ACL and physical platform acceptance remain part of release qualification.

Qualification of implementation source `aa0a6b2ee2f58073c4375c2a75917f4822e4edfe` (the following checkpoint edits documentation only):

- Build/design/type/version and whitespace checks pass. Full Node: **573 cases, 571 pass, 2 existing platform skips, 0 failures**, using the isolated Qt interpreter. The new actual-SDK cases cover FIFO, repeated identical text with distinct identities, changed-ID-input rejection, removal, Stop pause, auto-drain with nonoverlapping turns, cold baselines, explicit resume and crash/no-replay acknowledgment. Seven ledger contracts cover bounds, corruption, private files and retained identity after more than 100 completed/removed receipts.
- Full Python/Qt: **861 cases, 824 pass, 37 platform skips, 0 failures**. Ten focused queue cases pass. The Node integration also drives actual offscreen Qt Enter/Remove/Stop controls, reconnect and idle Send through the real Pi socket with synthetic prompts. This is widget/runtime evidence, not physical desktop acceptance.
- Browser suite: **106 cases pass**. DOM cases cover Pi unknown receipts and Harness rapid initial admission, including a null initial session. A real Native Messaging Pi bridge process negotiates capabilities, forwards durable baselines, queues/removes inputs and refuses Linux-chat queue access. Loaded Chromium extension parity remains a separate migration gate.
- Staged production runtime: **45 runtime/ownership/ws cases pass**, including the actual Qt and Browser-bridge fixtures, using staged files and bundled Node 24.19.0. No dependency or native component changes are introduced; the earlier 126-package/license inventory remains the packaging baseline. This is a refreshed staged tree, not an installed release artifact.
- In the real Harness GUI with an isolated synthetic provider, Stop preserves the waiting follow-up, reload restores its Paused row, and explicit Continue delivers it once through Pi's actual read-tool loop. Screenshots `queue-paused.jpg` and `queue-resumed.jpg` remain in ignored proof output. The repaired fixture reports no warning/error after reload. No installed state, production providers, model/speech settings or private chats are involved.

Initial verification found two meaningful compatibility issues: idle submissions after Stop/error failed to resume, and the initial null-session Harness render incorrectly treated a missing queue as a baseline. The corrected distinction between explicit idle Send and queue admission, and the null-state guard, are covered above. The first broad Node run also found an outdated Harness transport stub without the new baseline method; updating the fixture and verifying the returned baseline produced the clean full rerun.

Before this slice, PR head `2b3caff372954b0f5524ddbb8bdeee5fb3521dc7` passed all **17** hosted checks, including Debian, installed/Browser packages, Mac 14/26 bundles, Windows x64/ARM64, common platform contracts, Home, Handy and source/security checks. That supersedes the earlier failed `19e272f` qualification without establishing the original startup failure's sole cause. This queue slice needs its own matching-head hosted results. All other accepted P0/P1 gates remain binding; DSH is retained.

The queue implementation checkpoint is `aa0a6b2ee2f58073c4375c2a75917f4822e4edfe`. Build/type/design/version, private-source boundary, all local suites and the staged tree above qualify that source. No dependency/native artifact, installed selection or running owner application changed. Fresh matching-head hosted checks remain required for this queue revision.

## Responsive steering — October 10 source candidate

The queue qualification head `5e898ce22333298ee1be8ac630f3f38ca140853d` subsequently passed all **17 hosted checks**, including Debian/installed/Browser packages, Mac bundles, Windows x64/ARM64, common contracts, Home, Handy and source/security gates. That qualifies the earlier queue source, not this steering follow-up.

Historical steering implementation source: `17b7e16aa4d07b64cef05b66eba286ab0a8b90e5`. The existing AgentSession owns the correction and continuation. `PiSteering` creates one identified user message through its public owned Agent, composes `streamFunction` with a request-only abort signal, and binds delivery by the owned message reference. The run/tool signal remains live. A correction interrupts obsolete generation promptly; an already dispatched tool settles with its real result, and the remaining obsolete proposals are denied before dispatch. Corrections accepted during SDK startup or asynchronous payload preparation prevent an obsolete request from reaching the provider. The original host turn includes the correction; normal waiting follow-ups begin after it settles. No parallel agent or product continuation loop is introduced.

Promotion persists the existing receipt and observed turn before passing the input to Pi. Native, Browser bridge and Harness pass `expectedTurnId`; stale/cross-surface targets fail, duplicate promotion cannot create another message, and identical text retains distinct request IDs. Only one correction may await delivery. Successive delivered corrections are supported. Stop wins over new steering, returns only a publicly previewed, still-queued owned message to paused FIFO, and retains unknown delivery honestly. Crash recovery leaves both active and promoted receipts unknown and never replays them. The action ledger survives corrections: completed duplicate mutations and further changes after uncertain actions are denied, while reads remain available. A new human correction renews the bounded response-recovery budget without erasing action outcomes.

The Harness projection now updates the same assistant item when a status notice arrives between streamed deltas and the final interrupted SDK message. Browser inspection reproduced and then verified the duplicate-partial-output repair after reopening; the notice and original interrupted reasoning/text remain, and only one copy of the answer is shown.

Qualification for this source:

- Build/type/design/version, whitespace and tracked/history private-source boundary pass. Dependencies and native binaries are unchanged.
- Full Node: **587 cases, 585 pass, 2 existing platform skips, 0 failures**, using the isolated Qt interpreter. This includes actual Pi generation/preparation/payload/tool/Stop/crash contracts, exact message identities, composed hooks, durable receipts and interrupted rendering.
- Python/Qt: **861 cases, 824 pass, 37 platform skips, 0 failures**. The real offscreen Qt fixture also clicks Steer through the Pi controller and verifies same-turn correction and next-turn follow-up, each once.
- Browser: **106 cases pass** with its existing locked test manifest. A real Native Messaging Pi bridge fixture negotiates steering, rejects stale/cross-surface targets and delivers the original correction ID once in the same turn. This does not qualify a loaded Chromium Pi extension or physical platform use.
- Staged production: **50 runtime/ownership/ws cases pass** using refreshed staged product files, bundled Node 24.19.0 and source test drivers. The reviewed 126-package/license inventory remains the packaging baseline; this is not installed-release activation.
- The isolated Harness GUI queues a correction and follow-up, clicks Steer during synthetic generation, completes real read tools in order, and reopens Chat/Trajectory without console warning/error. The duplicate partial output found during this check is repaired and covered by a regression case. The fixture tab/profile/runtime are removed. An ignored local screenshot records the completed read.

At that checkpoint, the declared steering input was **literal accepted product text**, with SDK input handlers and skill/template expansion unavailable (`sdkInputTransforms: false`). The following source slice supersedes this limitation. Representative live providers, loaded Pi Browser extension, authoritative integration receipts, old-format/rollback history and Windows ACL/physical platform/installed qualification remain required. The accepted full P0/P1 migration, including adaptive routing, context-source provenance, inspection entry points, prompt/branch controls and service/voice/MCP/Home/mobile acceptance, is unchanged. DSH remains available; no selected release or running owner application changes.

## SDK input compatibility and original submissions

Implementation source `2f40eb7801fa68e995a90c8dcb672efa46c7c9b1` prepares an identified correction through Pi 1.1.0's public `extensionRunner.emitInput(text, undefined, 'rpc', 'steer')`, then expands only skills/templates already approved and loaded by that session. Chained transforms retain images. Registered extension commands are rejected before admission/promotion rather than executed as queued corrections. Browser keeps its restricted registered factories/resources. The selected MIT argument/substitution functions, immutable source and original notice are recorded in [sources](SOURCES.md) and the [vendor source record](../packages/runtime/vendor/pi/SOURCE.md); no package, private SDK import or independent agent loop is added.

Obsolete provider generation stops promptly even when a handler is asynchronous. The composed public finish hook holds the SDK boundary until preparation and its synchronous durable callback finish. Only admission/promotion holds the host state lock; reads, Stop and interaction replies remain responsive during processing. A consumed input completes its receipt once without claiming model delivery and records `input-handled` plus a durable status notice. Duplicate admission/promotion does not rerun handlers. Stop releases a stuck processing boundary and ignores late results; interrupted preparation remains unknown because a trusted handler may already have effects. Failure or process death during processing retains uncertain receipts, pauses waiting work and never replays handlers/inputs automatically. Existing action outcomes survive corrections.

Display `user/message.data.content` remains the actual SDK content, preserving exact native branch matching. Optional `submittedContent` retains the original accepted words when preparation changes them. Native/Browser/Harness Chat, copy/edit and Pi conversational memory prefer the original; Context shows effective prepared input. A handled correction preserves its original text in a status notice without creating a model/memory message. These ordinary private history records are distinct from opt-in diagnostic payload capture; [data disclosure](DATA-AND-SUPPORT.md) owns their retention semantics.

Qualification for this source:

- Build/type/design/version, whitespace and staged tracked/history private-source checks pass. No dependency or native binary changed.
- Full Node: **599 cases, 597 pass, 2 existing platform skips, 0 failures**, using the isolated Qt interpreter. Actual Pi fixtures cover chained transforms with image preservation, template quotes/defaults/slices, approved skills, handled inputs, duplicate identities, command rejection, held asynchronous preparation with responsive status reads, Stop/late-result suppression, malformed transform failure, process death/cold no replay and exact transformed-message branch/edit without changing the parent.
- Python/Qt: **862 cases, 825 pass, 37 platform skips, 0 failures**. Real offscreen Qt Steer runs both literal and approved transformed inputs, verifying original visible submission, exact receipt identity, same host turn and next-turn follow-up. This is Linux source/Qt evidence, not physical installed acceptance or Mac/Windows UI execution.
- Browser: **107 cases pass** with the existing locked test manifest. The actual scoped Native Messaging Pi bridge expands an approved template, retains original `submittedContent`, and verifies identity/same-turn delivery plus stale/cross-surface rejection. It does not qualify the loaded Pi Chromium extension.
- Staged production: **51 runtime/ownership/ws cases pass**, using refreshed staged product files, bundled Node 24.19.0 and source test drivers. The selected Pi utility's staged original license matches the reviewed upstream MIT text byte for byte. The 126-package/license baseline remains unchanged; this is not installed activation.
- The isolated Harness GUI types an original correction, clicks Steer, receives approved input-handler/template expansion and completes an actual read tool. Context shows the expanded request text; reopening Chat shows the original submission once. Console warnings/errors are absent. Ignored screenshot `outputs/harness-proof/input-prepared-context.jpg` records the prepared Context view. The temporary tab/profile/runtime are removed.

An initial actual-SDK test stalled because the full asynchronous steering reply held the global RPC serialization lock. Moving result settlement outside that lock fixed the reproduced status-read deadlock; the same controlled handler case now passes within the existing timeout. This was a lifecycle fix, not a timeout increase.

At the SDK-input checkpoint, earlier qualification head `216836fb9810f60dea9ec034e56222a3c423136e` had **21 hosted checks passing and one Windows ARM native-runtime job in progress**, with no failure at that recording. Those results qualify the earlier source, not this slice; fresh matching-head hosted checks remain required. Approved-input parity for corrections is now source-qualified. Full Harness prompt/command/library controls, loaded Pi Chromium, representative live providers and the remaining accepted P0/P1 gates in the delivery matrix remain open. No owner installation, model/speech settings or DSH workflow was changed.

## Loaded Pi Chromium extension

Implementation source `346b987283273ee9e59fcc2e8b9f925a46c3ae3f` qualifies the actual MV3 extension, product native-messaging host, Pi bridge and pinned Pi SDK in an isolated Linux Chromium profile. The synthetic provider directs real page snapshot, typing, one click and screenshot tools; the captured JPEG bytes reach its actual input. The real composer/row controls admit a correction and follow-up, promote the original correction ID within the same host turn, promptly close obsolete generation, expand the approved template, preserve original Chat text, remove an existing row and restore waiting work after reload. Stop leaves waiting input paused on reload; explicit idle Send resumes the older input before the new one. Existing Branch/Edit controls preserve exact native tool context, exclude future inputs, restore the original draft and leave parent history unchanged. This is not live Hindsight-bank acceptance.

The first loaded test found that each rendered streaming delta re-disabled Send despite negotiated queue support. The renderer now preserves the same `canQueue` state as the panel controls; ordinary unsupported sending, disconnected state and submitting state remain blocked. No layout/control placement changes. The regression is covered by actual Chromium streaming and a DOM test. Trusted `AUGMENTOR_PI_BROWSER_WORKSPACE` configuration isolates the bridge working directory; its default remains `~/Augmentor Browser Pi`, with existing surface guards. [Browser distribution](BROWSER-DISTRIBUTION.md) owns that setting.

Qualification:

- Build/design/type/version, whitespace and staged tracked/history private-source checks pass. No dependency/native binary changed.
- Full Node: **600 cases, 598 pass, 2 existing platform skips, 0 failures**. The loaded Pi case passes in this suite and separately in the staged tree; the existing loaded Codex and runtime fixtures pass.
- Browser: **108 cases pass**, including original submission rendering and the streaming queue Send regression.
- Staged production: **52 runtime/ownership/ws/loaded-Pi-Chromium cases pass**, with bundled Node 24.19.0, refreshed Browser files and source test drivers. The initial staged fixture could not launch its generated interpreter shebang from a path containing spaces; a temporary spaces-free alias fixes that fixture, and the complete staged rerun passes. This does not qualify an installer or owner activation.
- Python/Qt's **825 passes and 37 platform skips (862 cases)** remain the scoped evidence at `2f40eb7801fa68e995a90c8dcb672efa46c7c9b1`; native Python/runtime implementation is unchanged in this Browser follow-up and was not redundantly retested.
- Ignored screenshot `outputs/harness-proof/pi-loaded-queue.png` is visually inspected: original correction appears once, the ordinary follow-up remains above the composer, and Send/Stop stay visible. Chromium, fixture runtime and temporary profile are cleaned up. No owner browser/profile/model/speech state changed.

At that loaded-extension checkpoint, previous SDK-input qualification head `b16ff64be15374b2f284a0223985fe4f66f94cc5` had **12 hosted checks passing and three packaging jobs in progress**, with no failure at recording. Those checks qualified that prior head; matching-head results were required for the Browser source. Loaded Linux source/staged queue and branch controls were qualified with synthetic inputs. Live providers, Mac/Windows and other browser installations, live memory cutoff, Harness prompt/branch controls and every other accepted P0/P1 gate remained open. The following checkpoint supersedes the Harness branch-control gap; DSH is retained.

## Harness Branch/Edit controls and steering history

Implementation source `508958ad65fbe1b783ceb6600c4a06fd585b263e` adds Branch on persisted text replies and Edit on the latest human input in the local Harness. Streamed drafts and tool proposals are not branch targets. Branch creates/selects an exact native child without inference. Edit preparation and Cancel do not create a child; Send edit captures the revised words before asynchronous branching, selects the native parent prefix and admits that text through the existing durable queue. Newer typing and the prior composer draft are preserved. Late completion cannot change another selected conversation. Failed preparation retains a stable child identity for deliberate retry; after a confirmed successful Branch, a later intentional Branch gets a fresh child. Queue-admission uncertainty ends editing and remains owned by its durable receipt, without automatic resubmission.

Editing a steered correction now preserves earlier messages and tool evidence in its shared host turn. The display cutoff matches the public SessionManager parent; editing an initial input still excludes its turn start. New user display events include their originating `source.sessionId`; cloned prefixes preserve that origin and fill absent legacy origins in the child copy. Harness/Browser queue reconciliation and Native/Browser pending confirmation do not consume a child's request from an inherited parent's ID/text. Historical messages still render, and source journals remain unchanged. Selected Harness conversation identity survives tab reload in origin-scoped session storage; drafts/branch-operation state remain in memory. [Protocol](PROTOCOL.md) and [data disclosure](DATA-AND-SUPPORT.md) define the contract.

Existing Browser Branch/Edit buttons now show their actual connected/idle/submitting/capability guard. Supported queue Send remains available while working. This fixes the apparent-enabled controls whose callbacks previously returned during a turn; Native/Browser layout and placement are unchanged. No dependency, private upstream API, extra conversation loop, owner profile, selected artifact, running application or model/speech setting changes.

Qualification of that source:

- Build/type/shader/design/version, diff and tracked/history private-source checks pass. The reviewed **126-package** production inventory and selected DSH/Pi MIT notices are unchanged.
- Full Node: **612 cases, 610 pass, 2 existing platform skips, 0 failures**, using the isolated Qt interpreter. Actual Pi SDK checks edit a transformed/image steering input, preserve earlier interrupted assistant/user context, exclude the replaced prepared correction from the next real provider input, branch again at an earlier reply and leave the parent unchanged. Origin assertions include nested branches and new child messages. Eleven UI operation cases cover duplicate clicks, explicit stable-ID retry, a fresh later Branch, epoch/draft protection, Cancel and no automatic retry after uncertain admission.
- Full Python/Qt: **863 cases, 826 pass, 37 existing platform skips, 0 failures**, with offscreen Qt and PySide6 Essentials/shiboken 6.8.2.1 through the temporary interpreter alias without spaces. A real Window fold preserves pending child input on an inherited parent-origin message, then consumes only the child's own receipt. This is not Native end-to-end Branch/Edit acceptance.
- Browser: **113 cases pass**, including inherited receipt/text collisions for Browser/Harness queues and optimistic Chat, original submitted text, queue Send during streaming and actual enabled/disabled Branch/Edit guards. Loaded Codex and Pi Chromium proofs also pass in the full Node suite.
- Refreshed production stage: **53 cases pass** with staged Node 24.19.0, Host/Pi adapters, Browser files, Harness static files and working directory; drivers remain in source. This includes actual loaded Pi extension and Harness Chromium through the staged runtime. It is a staged-tree proof, not a complete installed release.
- Actual Harness Chromium drives parent prompts with real read tools, Branch at the earlier reply, Edit/Cancel, revised Send, reload, narrow 640×900 layout and a slow request followed by Stop. The isolated synthetic provider's actual received input retains prior native tool outputs and excludes future parent/replaced child prompts. Branch/Edit preparation and reload perform no inference; history responses for both source parents remain unchanged. Runtime exceptions and fixture stderr are empty. The staged screenshot `outputs/harness-proof/harness-branch-controls.png` is visually inspected. Temporary Chromium/provider/runtime profiles are removed; opt-in request capture exists only inside this disposable fixture.

Initial checks found an origin-confirmation path dereferencing an absent preview Window controller; the legacy-origin short circuit and safe session lookup fix it. Before this source, published head `01535c78ae6065f8ea6e9ce84c98ad97e96743a2` finished with **14 hosted successes, one Debian failure and two downstream package skips**. [Debian job 114233561466](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38059023893/job/114233561466) timed out while waiting for Edit after the test had treated queue Send as proof of idle. The first readiness-only test correction was insufficient: a broader rerun failed to select a Branch because those controls had no disabled state yet. The renderer guard fix, meaningful control-state regression and subsequent focused/full source/staged passes above supersede that local failure. No timeout increase or blind workflow retry is used; fresh matching-head hosted gates are required for this source.

Harness Branch/Edit is source/staged-qualified with synthetic inputs. Native end-to-end branching, live Hindsight memory cutoff, old-format/history migration, representative live providers and other OS/browser/installed acceptance remain open. The delivery matrix and every accepted P0/P1 requirement remain binding: adaptive routing/settings, context-source provenance/indexed history/native inspection, prompt library/composition, authoritative integration receipts, memory controls, actual voice/audio, wiki/search/MCP, plans/jobs/delegation, Home/embedded/mobile/multiple windows and release/rollback/privacy acceptance are still required. DSH is retained; no installed promotion or retirement is qualified.

## Native Branch/Edit and ordinary SDK inputs

Implementation source `3100486cc75b3bbfdeacf8935b56b7fa83d7eb17` on `feat/augmentor-harness` extends the same Pi 1.1.0 session owner. The production Qt `Window(preview=False, harness='pi')`, Controller, Pi client and owned socket now have end-to-end synthetic Branch/Edit evidence. The independently authored fixture uses actual QTest mouse clicks on rendered message anchors and Enter/Cancel/Stop controls. It branches at an earlier persisted reply, preserves its prior native read results, excludes future parent input, edits original template text, restores the previous draft on Cancel/submission, leaves both parents unchanged and reopens the saved selected child without inference/replay. Active-turn Branch is refused. The following checks supersede the earlier Native end-to-end source gap; live Hindsight cutoff and installed/physical acceptance remain open.

That actual Native fixture exposed a functional gap: ordinary `Session.prompt` disabled skill/template expansion, so a selected saved template remained literal. Ordinary/FIFO inputs now use the SDK's approved resource expansion with `source: rpc`, preserving raw-handler ordering, transformed images and original `submittedContent`. Registered extension commands are refused before durable admission and revalidated before dispatch. The exported `PromptOptions.preflightResult` callback supplies SDK RPC disposition; upstream calls it an internal RPC hook. This is a pinned, tested exported PromptOption, not a private import/field or a claim of an independently stable API. Upgrade qualification must cover it. Full library/editor and command controls remain required.

An extension-consumed ordinary input completes once without primary model delivery, records an `input-handled` outcome and durable own-origin status, and clears its Native/Browser optimistic input without creating a human/model/memory message. Stop during ordinary preparation blocks provider dispatch but awaits trusted handler settlement; arbitrary handler effects may already exist. The single SDK owner remains occupied until settlement. Its receipt stays unknown and paused even after late SDK-native delivery, and its original queue text survives restart until explicit acknowledgment. Crash/failure and repeated stable-ID RPCs cannot replay the handler. `host.describe.promptInput`, [protocol](PROTOCOL.md), [queue contract](QUEUE-AND-STEERING.md#pi-ordinary-input-preparation) and [data disclosure](DATA-AND-SUPPORT.md) expose these boundaries.

Harness startup and conversation selection now keep composer/model/history/Continue/Trim actions unavailable until subscription, history and model baselines are ready. Polling skips a pending selection, and creation/selection epochs guard late results. A Chromium fixture delays one real `events.subscribe` request, verifies that Enter preserves the draft with zero inference, releases that actual request and exercises the normal workflow. Failure output now includes bounded synthetic DOM/runtime/request/fixture evidence. No layout/control placement or timeout increase is used.

Qualification of this source:

- Type/build/shader/design/version, whitespace and tracked/history private-source checks pass. Node is **24.19.0**; Pi remains **1.1.0**; isolated Qt uses **PySide6 Essentials/shiboken 6.8.2.1**. No dependency, native binary or selected upstream source changes; reviewed **126-package** inventory and DSH/Pi MIT notices remain unchanged.
- Full Node: **614 cases, 612 pass, 2 skips, 0 failures** (`AUGMENTOR_PYTHON=<isolated-Qt-python> npm test`). The two skips are opt-in real controlled-memory-engine Codex tests, not platform skips; earlier count labels should not imply those live engines were exercised. Ordinary handler chain/image/template/skill/handled/command/Stop/crash cases use the actual Pi SDK and the synthetic provider's received requests. The Native fixture permits exactly nine primary requests: four read-tool rounds and one stopped request; Branch/Cancel/reopen/handled input add none. A valid independently generated RGB PNG replaces an invalid earlier image fixture that failed ordinary SDK normalization; this was a fixture correction, not a provider/SDK defect.
- Full Python/Qt: **864 cases, 827 pass, 37 platform/dependency/environment skips, 0 failures**, with offscreen Qt and a temporary interpreter alias without spaces. Own-origin handled status consumes matching pending text; inherited status cannot consume a child submission. Skips include unavailable GStreamer introspection, an isolated D-Bus requirement and actual Mac/Windows mechanisms; physical audio and those native OS mechanisms are not established by this run.
- Browser: **114 cases pass** (`node --test apps/browser/test/*.test.mjs`). Handled status removes matching own-origin optimistic input, inherited status does not, and no fabricated answer is added. Existing loaded Pi/Codex Chromium cases pass in the full Node suite.
- Refreshed production stage: **54 distinct cases pass** with bundled Node 24.19.0: runtime/ownership/loaded Pi Browser (**49**), staged-root WebSocket contracts (**4**) and actual Harness Chromium (**1**). The runtime/owner/Browser driver command uses `AUGMENTOR_PI_TEST_ROOT=<stage>`; WebSocket qualification explicitly uses `AUGMENTOR_WS_TEST_ROOT=<stage>`. Source test drivers are separate from staged Host/Pi adapters, Native/Browser/Harness files. This is not a complete installer or owner activation.
- Ignored `outputs/harness-proof/native-branch-controls.png` is visually inspected after saved-child reopening in the production Qt window. Fixture provider/extensions, state, microphone-disabled development Window and Chromium profiles are isolated and cleaned up; owner applications, credentials, model/voice settings and original histories are untouched.

Preceding published head `b5fc588b23d1410c2b63d6ba01c6d7f35eb48fb8` has a terminal [Debian failure](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38061208106/job/114239901573): Harness Chromium timed out waiting for its first fixture answer (`The note says: Harness fixture ready.`). The old failure lacked enough DOM/runtime/request evidence to establish the sole cause. This source proves the startup/selection guard and adds failure diagnostics; passing local runs are not proof that this was the sole hosted cause. At recording, prior-head checks had 18 successes, one failure, two downstream skips and Windows ARM native-runtime job [114241410993](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38061208097/job/114241410993) still running; it was re-polled through that live handle without restart. Fresh matching-head checks remain required.

The accepted full P0/P1 scope remains binding. Adaptive routing/settings, source provenance and indexed history, Native/Browser inspection entry points, Harness Prompt Library/editor and command composition, live memory/control/cutoff acceptance, integration job receipts, actual Resonant Voice/audio, wiki/search/MCP operations, plans/goals/jobs/delegation, Home/embedded/mobile/multiple windows and complete OS/installed/update/rollback qualification remain. No release promotion or DSH retirement is qualified.

## Prompt editor catalog ordering — October 14

The shared Browser/Harness editor could apply an older automatic catalog response
after a confirmed Save. That response removes the newly saved choice from the
list. Selecting its absent ID leaves no selected record, so Delete opens no
confirmation. An authored Chromium barrier holds an actual pre-create service
snapshot until after Save and reproduces the **cancel delete confirmation**
timeout from b6/Validate **38635451143**. This establishes the failure class;
the precise hosted response order was not captured.

Catalog reads now carry a view epoch. A newer read, admitted mutation or closed
editor retires older replies/errors before they can paint the list, draft or
notice. A retired Reload selected cannot replace edited fields. Automatic polling
permits one read at a time, so a slow service neither accumulates requests nor
perpetually invalidates its own replies. Explicit Refresh/Reload remain available.
The service owns all revisions and mutations; confirmations, stale-write refusal,
unknown-write handling, layout/CSS and two-step clipboard/Send behavior remain.
No request, click or uncertain mutation is automatically repeated.

Five common DOM regressions fail against the preceding editor and pass with the
fix. The strengthened real Chromium test fails against the preceding ordinary
tree at the lost saved option; with the fix it retains that option and completes
actual Cancel/Confirm, Native conflicts, clipboard insertion, draft improvement
and no-replay assertions. The existing original test, under the controlled old
response ordering, fails at the exact confirmation timeout. Focused DOM checks
pass **15/15**, full Browser checks **121/121**, and the actual GUI case passes.
These use independently authored records, a private real service/Host and a
synthetic provider; they import no owner prompt, key, profile or history.

The editor is shared source for Linux/macOS/Windows; no OS adapter, protocol,
data format, supplier selection, dependency pin or native UI change is needed.
Its 15 common DOM checks are added to all three SDK-platform jobs using the
existing locked Browser test dependencies.

At **5eeaf86710524b4f444dac96a7a905484000b438**, strict check/build, version and
source-boundary checks pass. Source/fresh ordinary **267/267 each across 64 files**
include all **44 Harness Chromium files**, the 15 common DOM cases and eight
explicit native Office cases, with two workers, unchanged existing deadlines
and zero skips/cancellations. Full Browser **121/121** and the real Qt/shared-
service prompt-editor proof pass Save/Rename, external conflict/draft retention,
stale-save refusal, Cancel/Confirm and clipboard insertion without automatic Send.
The Qt check is an offscreen Linux fixture, not physical Mac/Windows acceptance.

All **921 compiled files** and **2,048 executable source/test/fixture files**
match the fresh ordinary tree. The separately served shared editor source has
changed. Compiled differences from the preceding build are the existing temporary
spreadsheet overlay identity, its referencing chunk name and build/asset metadata;
the original GUI/worker bodies match after those exact names are normalized.
Initial single-file/set-order inventory assumptions failed and remain retained;
the corrected check verifies actual matching source/ordinary bytes, both asset
sets and referenced files without changing a build or supplier input. Original
GUI/CSS and supplier records are unchanged. Production **20,847 dependency
entries / 155 npm instances / Node 24.19.0** remain unchanged; the existing
**1,932 Browser test dependency entries** also match their test-only copy.
Eleven packaging/source-boundary cases pass with the Office gate still closed.

Read-only postflight verifies current/prior review inventories
**24,305/24,288 entries**, all four review processes, selected configuration and
38 canonical pre-existing changes; Qwen models remains HTTP 200. No owner prompt,
profile, history, credential or draft is read or replaced. Model/speech/GPU
placement and installed/review artifacts remain unchanged.

The preceding **6cb41d1** [three-platform SDK 38639750952](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38639750952)
and [Windows desktop 38639750927](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38639750927)
pass; those do not include this new editor or its added DOM step. Follow-up **271e1aedba84976129f00490b96f27f0893357af** [SDK 38641804850](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38641804850) passes all three platforms with the new editor and **15/15 shared prompt DOM cases each**, zero failures/skips/cancellations. Its [Validate 38641805015](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38641805015) passes main Node 1,202/29 identified skips, Browser 121/121 and Python/Qt 875/45 identified skips, then refuses the retained Office gate. Wider hosted/platform, installed/physical, older Trajectory timeout causality, full
instruction/semantic behavior and broader migration/release gates remain open.
Running owner previews retain their preceding editor until separately qualified
activation. No binary publication or DSH retirement follows.

[Portable qualification record](../release/harness-prompt-catalog-ordering.json)
records the exact cohort and limits. With existing development prerequisites:

```sh
node --test apps/browser/test/prompt-editor-ordering.test.mjs apps/browser/test/prompts.test.mjs
node --test tests/harness-prompts-chromium.test.mjs
```

## Shared prompt library and editor

Implementation source `88569bb54d03c0e549101be33fcc0c67310ac86a` reuses Augmentor's existing public Browser picker, editor, clipboard rule and presentation dependencies through a fixed Harness asset allowlist. `apps/harness/prompt-library.js` adapts requests to the same Pi Host/shared service. Stable IDs, numeric revisions, validation, transactional writes and unknown-write/no-replay semantics remain owned by `services/prompt-library`. There is no second prompt database, importer or agent loop. Harness `prompts.improvementSave` maps to the existing service `prompts.improvement.save`, preserving the ordinary two-component RPC method format.

The sidebar opens the editor after authenticated startup, including before creating a conversation. Save/Delete check the selected revision; concurrent Native changes refuse stale writes and preserve the Harness draft. Refresh updates choices without replacing edited fields; Reload selected explicitly replaces them. Rename preserves identity; Delete uses confirmation. Separate improvement instructions save/reload/default the same revisioned setting used by supported product surfaces. Their section explicitly labels Pi's Improve prompt action unavailable. Editor operations perform no inference.

The shared picker retains two-step Enter, Tab, arrows, completion clicking and Escape. Selection inserts an editable draft; the next explicit Enter submits through the existing queue. `[clipboard]` reads one selection-time snapshot for every token, without recursively expanding tokens within copied text. While insertion is pending, Enter and Harness form submission cannot send the alias. Changed draft/cursor or conversation/edit context prevents late success/failure from replacing the new draft. Catalog failure preserves the alias on Enter with its visible error; Escape or explicit Send retains literal submission. Shared saved prompts and approved SDK Markdown templates are distinct resources: the selected/edited draft becomes the submitted original, while the library template stays unchanged. Composer/editor drafts remain in memory; page reload reads the committed library without replaying a write.

Qualification:

- Full Node: **615 cases, 613 pass, 2 opt-in controlled-memory-engine skips, 0 failures**. Full Browser: **116 pass, 0 failures/skips**. Full Python/Qt: **864 cases, 827 pass, 37 platform/dependency/environment skips, 0 failures**. Skipped live engines and physical OS/audio behavior are unqualified.
- **55 staged cases pass** with bundled Node 24.19.0 and both `AUGMENTOR_PI_TEST_ROOT` and `AUGMENTOR_WS_TEST_ROOT`: runtime/owner/loaded Pi Browser (49), staged WebSocket checks (4), and Harness Branch/Edit plus shared prompts (2). Host/Harness/changed shared presentation bytes match source. The existing 126-package inventory, native binaries and selected MIT notices are unchanged. The ignored candidate is not selected or installed.
- `harness-prompts-chromium.test.mjs` uses real Chromium controls/keys, authenticated HTTP, Pi SDK, shared SQLite and production Native Python `PromptClient` in private fixture state. It qualifies CRUD/rename, concurrent prompt/instruction conflicts, delete Cancel, reload/default/save, page reload, held initial catalog/clipboard reads, repeated Enter, form-submission refusal, one actual browser clipboard snapshot, identical new-conversation draft protection and injected catalog transport failure. Only explicit second Enter performs the expected two model requests and actual read-tool round. Network evidence checks both deliberate stale-write responses; other runtime/CSP/network warnings fail. This is Harness plus Native-client evidence, not loaded Native/Browser prompt-editor GUI or live-provider acceptance.
- The actual 640×900 editor screenshot `outputs/harness-proof/prompt-library.png` is visually inspected; controls fit and the original conversation draft remains behind the modal. Fixture-owned service/Pi/browser processes and temporary profiles are joined/removed. The test uses an isolated browser clipboard and synthetic text, never the owner's clipboard or library.

The initial broader run failed because its new log assertion counted the two deliberate conflicts as unexpected, the missing favicon produced a 404, and the staged Branch fixture sent before child selection finished. The final test captures each actual conflict body before navigation evicts it, checks only those known failures, uses a local empty favicon and waits for enabled Send. An intermediate attempt to read evicted bodies after reload failed and was corrected. Final source/staged checks pass without increasing a timeout. These findings do not prove the sole cause of the earlier `b5fc588` Debian first-answer failure.

At recording, preceding published head `e154271141a528cdc889530241e67ccaa2015aed` has **20 hosted successes and two live Windows native-runtime jobs**, no failure: [x64](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38063962453/job/114249951751), [ARM64](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38063962453/job/114249951755). The previously live `b5fc588` [ARM64 job](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38061208097/job/114241410993) is now authoritatively completed/successful. Existing handles were inspected without restarting them. Fresh matching-head hosted checks remain required for this source.

This supersedes the earlier Harness picker/editor source gap only. The full accepted P0/P1 scope remains binding: Pi prompt improvement and command/resource/instruction composition; adaptive thinking/settings/routing; provenance, indexed history/search and Native/Browser inspection entry points; live Hindsight bank/cutoff/capture/processing controls; authoritative integration receipts; actual Resonant Voice/audio; wiki/metafolder/search/MCP operations; plans/todos/goals/jobs/delegation; Home/embedded/mobile/multiple windows; and complete platform/package/installed/update/rollback/privacy acceptance. DSH remains available. No merge, promotion, owner installation or retirement is qualified.

## Adaptive Reasoning and effective thinking controls

Tested implementation source: `0d36c3cecad0637169156aead943eb1ba6311f08`, on `feat/augmentor-harness`; qualification recorded 10 October 2026, 16:44 UTC. The subsequent qualification commit changes documentation only.

The October 10 candidate ports the selected public MIT Adaptive Reasoning 0.2.3 pure policy into the existing Pi 1.1.0 owner. [Source attribution](../packages/runtime/vendor/adaptive-reasoning/SOURCE.md) identifies the public archive, exact upstream commit and original notice. Policy and MIT license bytes match the already distributed public archive. The Pi adapter/settings and declarations are independently authored product code. The compiled/staged distribution retains the selected notice; npm dependencies, reviewed 126-package inventory and native binaries are unchanged.

A saved Manual/Adaptive mode and supported base effort belong to each conversation. Native SDK effort history is preserved on explicit changes; older conversations recover their native level, and branch/restart keeps current saved settings without inference or replay. Global enable, text-only behavior, preset inclusion and exact provider/model tier mappings belong to private profile settings. Defaults have no mappings: there is no automatic model selection or speculative lowering of existing effort. A model change refuses an unsupported saved level, and a mapping refuses unavailable models/unsupported effort before persistence. Profile writes share the existing settings revision; per-chat writes use a separate revision. Active chats prevent the corresponding changes. [The protocol](PROTOCOL.md#adaptive-reasoning-and-saved-effort--october-10-candidate) owns the exact contracts.

The adapter composes public `prepareRequest` after existing session/virtual routing and classifies only host-correlated SDK-delivered human input, including handler/template/skill transformations and retained media. It uses the selected local policy rather than another inference call. Tool continuations have at least a medium tier; tool errors raise the next request's tier to high. Short follow-ups retain the prior in-process tier; after a restart the first follow-up is conservative. Policy tiers map to explicitly configured actual SDK efforts for the physical request model. Manual, disabled, excluded or unmapped requests preserve the preceding effort and tool schemas.

For bounded supplied-text transformations the policy adds fixed editing guidance and removes tool schemas after the SDK's public `transformContext` projection. It does not remove executable tools from canonical state: the composed guard blocks any attempted call before prior approval/execution hooks. The next ordinary/failed-tool continuation restores schemas, and disposal restores prior hooks. Media and structured/codemode/voice delivery contracts retain tools; both early tool contracts and later projected protocol sections are checked. Synthetic policy examples qualify consequential greetings, prompt editing, quoted/trailing instructions, ambiguous source and unknown task fallback. Broader source provenance remains unavailable; this policy-specific contribution is not a complete provenance explorer.

The requested Harness Reasoning dialog administers saved effort/mode and profile controls/mappings. Supported levels come from the actual model catalog. Saves are revision guarded, conflicts preserve the unsaved draft, and Reload explicitly discards it. Conversation changes/working state invalidate an open dialog; stale asynchronous results cannot replace a different conversation's settings. The dialog does no inference. Context shows SDK-requested effort separately from saved effort and exposes the immutable decision and fixed contribution. Provider fields can differ from requested effort; retained payload inspection is the supported boundary for exposed wire fields. Native/Browser layouts are unchanged, and their effort controls remain required.

Qualification and failure evidence follow below. This is a source/staged candidate: representative live providers, virtual-to-physical routing acceptance, Native/Browser settings GUI, and the remaining full P0/P1 delivery matrix remain open. No owner settings, selected release, running application, voice placement or DSH availability changed.

Qualification for this slice:

- Type/build/shader/design, version consistency, whitespace and tracked/history private-source boundary checks pass.
- Full Node: **636 cases, 634 pass, 2 opt-in controlled-memory-engine skips, no failures**. Full Browser: **116 pass, no failures/skips**. Full Python/Qt: **864 cases, 827 pass, 37 platform/dependency/environment skips, no failures**. These skips do not qualify live engines or physical OS/audio behavior.
- **57 staged cases pass**, with bundled Node 24.19.0 and both stage-root selectors: runtime/owner/loaded Pi Browser (50), staged WebSocket contracts (4), and actual Harness Branch/Edit, prompts and reasoning Chromium (3). Changed compiled runtime, Harness files and selected MIT policy/notice bytes match source. The ignored production candidate is unselected; this is not an installer, running-owner or release-promotion result.
- The real SDK/socket/synthetic HTTP provider qualifies neutral defaults, received effort, request-only guidance/schema omission, attempted-call refusal before execution, high-tier failure continuation with restored tools, Manual mode, unsupported model refusal, per-chat/global stale revisions, missing/duplicate config refusal, active-chat guards, branch/restart persistence and no inference/replay from settings. Public-hook unit fixtures additionally cover routed physical model selection and late structured projection; virtual/live-provider qualification remains required.
- Actual Chromium controls/authenticated HTTP qualify Manual/Adaptive saves, explicit tier mappings, a deliberately stale global save preserving the draft, explicit reload, reload persistence without inference, two actual provider requests and Context selection/decision display. Exactly the expected `reasoning.configure` HTTP 400 is allowed; unrelated runtime/CSP/network warnings fail. The 640×900 scrollable dialog screenshot `outputs/harness-proof/reasoning.png` is visually inspected. Temporary fixture profiles/helpers are joined and removed; owner state is never used.

Initial verification found the SDK's forced prompt projection discarding a contribution applied only at `prepareRequest`; composing the later public `transformContext` fixes the actual received payload and adds a regression case. A missing HTTP allowlist entry for the new two-component RPCs was fixed. Fixture corrections address an unavailable default QtTest interpreter using an isolated spaces-free interpreter alias, initial DOM/viewport readiness, malformed reload selector quoting, clicking while settings reload was pending, and explicitly choosing the continuation because Context preserves the selected request. Final source/staged checks pass without increasing a timeout. These findings do not establish the sole cause of historical Debian failures.

At recording, preceding published head `5e91cf1cd967a17739da33846c9e1d13e6b08218` has **20 hosted successes, two live Windows native-runtime jobs, no failure**: [x64](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38065808755/job/114259167875), [ARM64](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38065808755/job/114259167949). The previously live Desktop/Debian/Mac package handles completed successfully. Existing jobs were inspected without restarting them. Fresh matching-head hosted gates remain required after publication.

The full accepted P0/P1 scope remains binding in the delivery matrix and [migration specification](AUGMENTOR-HARNESS-MIGRATION.md): Native/Browser adaptive controls and live/virtual routing; Pi prompt improvement and full command/resource/instruction composition; complete context provenance/indexed history/search and inspection entry points; live Hindsight bank/cutoff/capture/processing controls; authoritative integration receipts; physical Resonant Voice/audio; wiki/metafolder/search/MCP; plans/todos/goals/jobs/delegation; Home/embedded/mobile/multiple windows; and complete platform/package/installed/update/rollback/privacy acceptance. Do not merge/promote, activate an owner release, retire DSH or mark the full migration complete from this slice.

## Native and Browser reasoning controls

Tested implementation source: `0441e4af31540312db2310fa50967f4969230bb3`, on `feat/augmentor-harness`; qualification recorded 10 October 2026, 17:16 UTC. The following qualification commit changes documentation only.

The October 10 follow-up connects standalone Native Settings → Reasoning and Browser Models → Reasoning to the same Pi host settings owner. Native uses a new Qt dialog through the existing private IPC client, with capability-gated entry and conversation/model/controller guards. The scrollable policy tab follows the owner's palette; existing chat layouts, appearance/model/speech preferences and other harness workflows are preserved. Manual/Adaptive mode, supported saved effort, profile enable/text-only/presets and exact tier mappings have the same meaning on all three surfaces. No separate store, classifier model or conversation loop is added.

Browser and Harness now share `apps/browser/extension/pi-reasoning.mjs`. Harness serves that reviewed module through one fixed local asset path; no arbitrary extension files or external resources are exposed. Standalone Browser refreshes current selection before opening, then binds each action to the selected conversation through a fixed action map. Caller-supplied session IDs cannot override that identity; unknown/prototype actions, wrong harness/phase, viewed/unselected chats and SDK workspace administration are refused. The native messaging bridge additionally rejects Linux chats. Opening can create the selected blank Pi conversation without submitting a prompt. Open forms participate in existing maintenance admission; context/model/working changes invalidate dialogs and late results. Global profile changes retain the Host's all-chat idle and revision checks. Embedded/SDK controls remain a separate migration gate.

The production Qt fixture opens the real Settings button with mouse events and tests the actual Pi socket. It qualifies manual saves, exact supported mappings, a deliberately stale global save preserving the draft, explicit reload, Adaptive save/status, saved settings on reopening and conversation-change closure. Its settings actions perform zero provider requests, and it restores fixture-owned initial settings. Native profile/conversation screenshots are inspected at 580×650. The initial light scroll background made white labels unreadable; disabling automatic background fill follows the existing Native settings pattern and restores correct contrast without changing appearance preferences.

The loaded Chromium fixture uses the real extension/settings page, Native Messaging host, Browser bridge, Pi SDK and a synthetic provider/page. It opens settings before the first inference, saves Manual `high`, maps the high task tier to `medium`, then verifies those exact received request fields in Manual and Adaptive modes. Reload restores saved mode/effort; an unselected parent remains unchanged. Wrong-conversation and prototype actions are refused. The inspected 640×900 dialog fits its scrollable viewport; unexpected settings runtime/CSP/log errors fail the test. Existing tool/screenshot, steering, queue, Branch/Edit and preserved-parent checks remain part of that loaded fixture. Synthetic providers establish transport/settings behavior, not live model competence or provider acceptance.

Qualification:

- Full Node: **637 cases, 635 pass, two optional controlled-memory-engine skips, no failures**. Full Browser: **116 pass, no failures/skips**. Full Python/Qt: **864 cases, 827 pass, 37 platform/dependency/environment skips, no failures**. Skipped/live engines and physical OS/audio behavior remain unqualified.
- **58 staged cases pass** with bundled Node 24.19.0 and both stage-root selectors: runtime/owner/loaded Pi Browser (51), staged WebSocket contracts (4), and Harness Branch/Edit/prompts/reasoning (3). Source test drivers are separate from staged Host, Native, Browser and Harness files. Changed production bytes match source. Developer Browser test dependencies copied during refresh were removed before final staged verification. The reviewed root 126-package/native/MIT inventory is unchanged; the ignored candidate is unselected and is not a complete installed release.
- Type/build/shader/design/version, whitespace and tracked/history private-source checks pass. Selected MIT policy/notice bytes remain unchanged. Temporary fixture helpers/profiles are joined and removed; the test interpreter alias is removed after completion.

Initial fixture corrections include an undefined stage-root variable, malformed diagnostic assertion syntax, refreshing Browser selection before opening, waiting for its enabled idle button, and waiting for actual document replacement on CDP reload. The prior prompt test could accept enabled controls from the old document and install its held-fetch hook into a disappearing execution context; the reload helper now verifies a new document before continuing. The full Python command initially omitted native import paths, then its synthetic Handy launcher exposed an interpreter path containing spaces. Using the same spaces-free interpreter alias for the entire suite passes the targeted 22 dictation cases and full Python suite without changing speech behavior or increasing a timeout. One earlier Browser run missed the expected JPEG; its sole cause remains unproven. Final source/staged loaded fixtures verify actual JPEG delivery and all existing browser operations.

Preceding published `56c2ce441b72579542622ea243bd8d0e0a1f43bd` is now authoritatively **17 hosted checks completed/successful, no failure or registered live check**. This is evidence for that preceding head; fresh matching-head gates remain required for the new Native/Browser source. No job was blindly restarted. [The full migration specification](AUGMENTOR-HARNESS-MIGRATION.md) remains binding: live/virtual adaptive routing and embedded settings; Pi prompt improvement and full command/resource/instruction composition; complete provenance/indexed history/search and inspection entry points; live Hindsight banks/cutoff/capture/processing; authoritative integration receipts; actual voice/audio; wiki/metafolder/search/MCP; plans/todos/goals/jobs/delegation; Home/mobile/multiple windows; and full platform/package/installed/update/rollback/privacy acceptance. Do not merge/promote, activate an owner release, retire DSH or mark the full migration complete from these controls.

## Pi prompt improvement across Native, Browser and Harness

The October 10 candidate adds Improve prompt to standalone Pi surfaces through the existing shared instruction service and one isolated Pi SDK 1.1.0 draft session. Tested implementation source: `97376d2a0144f8b158215bdcbca14e335e4b2336`, on `feat/augmentor-harness`; qualification recorded 10 October 2026, 17:52 UTC. The following qualification commit changes documentation only. This is a source/staged slice; it is not selected, installed, merged or evidence that the complete migration is finished.

`PiPromptImprovement` uses supported `createAgentSession`, an in-memory SessionManager, an explicit selected model and private model/auth runtime, and an in-memory SettingsManager. Resources, project context, skills, templates, extensions and all tools are disabled. Managed install reporting, analytics, cache warming, transport/session retries and compaction are disabled. A composed public transformContext hook also removes the SDK-added cwd section, keeping private profile/project paths out of the request. Receipts distinguish selected and effective SDK stream model. The draft goes as the only human message; the saved improvement instructions are a revision-checked snapshot. The inline editor override preserves the draft's language, scope and unresolved ambiguity and requests a JSON rewrite; it does not answer or execute the draft. No separate main-conversation agent loop is created. Model substitution, extra requests, tool output, truncation and invalid/oversized rewrites are refused. The model request has an 8,192-token ceiling further limited by the selected model, a 60-second deadline and strict draft/instruction/result character bounds. Synthetic providers prove these contracts, not real model rewrite quality.

The Host serializes admission and releases its state lock during the request, so cancellation and inspection remain responsive. Only one draft operation is admitted; new chat prompts, provider reload/configuration and maintenance shutdown are refused while it is active. Public SDK hooks bound provider dispatch to one request and refuse tools. Each attempt has an explicit editor scope/request identity. An active duplicate shares its operation; an ended, cancelled, interrupted or unknown attempt is never automatically replayed. Cancellation arriving before admission records a tombstone. Private receipts survive restart and distinguish completed/failed/cancelled/interrupted status, request count, selected model, instruction revision, timings, safe failure stage/finish reason and SDK-normalized usage. They retain neither draft, rewritten output, raw instructions nor credentials. Receipt metadata is retained until the profile state is removed; there is no automatic pruning that would forget an old attempt identity. SDK zero usage fields can mean unavailable; they are not independently verified backend billing. A full receipt browser and live/virtual model qualification remain open.

Native uses the existing composer animation, Cancel/Escape, Undo and current layout through private IPC. The capability-gated control captures controller/conversation/model and drops stale callbacks; typing, new chat, model/controller change and lost/running context cancel the draft operation. Responses are delivered on the Qt thread. The adapter reads no DSH token or HTTP product endpoint. Browser uses its existing Improve control and animation, fixed selected-conversation messages, a native messaging bridge that rejects Linux chats, and the same Host. Opening a blank owned conversation does not submit an inference request. Browser cancellation remains available during mutation; Escape also works when the clicked Improve button holds focus. Changed typing/model/conversation/phase invalidates late replies. Embedded/SDK workspace administration stays unavailable. Harness has a small composer Improve/Cancel/Undo control, serves its existing animation through fixed reviewed local assets, and binds results to conversation/model/epoch/draft. It never sends the rewritten draft automatically. Existing Native/Browser composer layouts and owner settings remain intact.

Qualification on Linux with Node 24.19.0:

- Full source Node: **638 cases, 636 pass, two optional controlled-memory-engine skips, no failures**. Browser: **116 pass**, no skips/failures. Python/Qt: **864 cases, 827 pass, 37 existing platform/dependency/environment skips**, no failures.
- Actual SDK/authenticated Harness HTTP/private socket cases verify request content and empty tools, no project instruction/history/memory leakage, one request, valid/invalid/tool/truncated output, cancellation before and during dispatch, duplicate/unknown identities, instruction conflicts, maintenance/provider guards, no private payload in durable receipts and unchanged parent display/diagnostic history. Production Qt mouse/keyboard events verify rewrite/Undo, invalid output preservation and Escape/typing/new-chat cancellation of the actual provider request. Loaded Chromium Native Messaging/Browser and rendered Harness verify one rewrite, Undo, unchanged parent history and cancelled provider/late typing behavior. Native and 640×900 Harness controls are visually inspected.
- **59 staged cases pass in one final run** in the ignored, unselected `outputs/harness-production-4` candidate: runtime (49), owner (1), loaded Browser (1), draft improvement/Native (1), ws security (4) and rendered Harness Branch/Edit/prompts/reasoning (3). The Native improvement client is explicitly bound to staged files and all fixture home/XDG/profile paths are isolated. Both `AUGMENTOR_PI_TEST_ROOT` and `AUGMENTOR_WS_TEST_ROOT` select the production tree. Source drivers remain separate; bundled Node is 24.19.0. Root 126-package/npm/native/MIT inventories and dependencies are unchanged; production Browser test dependencies remain excluded.

Fixture failures were inspected and corrected: the synthetic provider initially expected a system role while Pi supplies a developer role; the runtime correctly refused the resulting tool call. The diagnostic baseline includes the pre-existing session-open observation. Maintenance checks use private IPC because the Harness deliberately does not expose shutdown/provider administration. Duplicate cancellation can settle before its second admission; both interruption and the no-replay refusal are checked together with a single received provider request. Harness cancellation checks fetch the actual CDP response body. A Browser Escape test exposed that the clicked button held focus; the production key handler now cancels from the document. No timeout was increased.

The preceding published head `08db5ac390bfbd4c7dfe30f3d73683c7babdce67` completed **16 hosted checks successfully and one terminal failure**. Mac 26 run [38071333245/job 114269384703](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38071333245/job/114269384703) fails the existing `native-memory.py` refresh after capture-paused Send with `Native memory timeout: []`. The same fixture passes locally at its original deadline, including the full suite; its sole Mac cause is not proved or fixed by that fact. The fixture now reports phase, pending companion method/duration, panel status/busy and controller run state on failure, without payloads. The initial suggestion of an unused DSH controller was disproved: Window's default preview mode creates none. Previously live Mac 14 job `114269384640` and Debian job `114269468518` now have terminal success. No live job was blindly restarted. Fresh matching-head hosted/platform checks remain required.

The accepted [full P0/P1 migration](AUGMENTOR-HARNESS-MIGRATION.md) remains binding. Live/virtual draft and adaptive routing, embedded controls, full command/resource/instruction composition, complete provenance/indexed history/inspection, live memory, integration job receipts, actual voice/audio, wiki/MCP, plans/jobs/delegation, Home/mobile/multiple windows and complete platform/installed/update/rollback/privacy acceptance remain. Preserve DSH and old local work; do not promote, retire DSH or mark the migration complete from this slice.

## Native and Browser conversation inspection

Tested implementation source: `ffcacf4bd7b829516dd797a34b033b09e1c72716`; qualification recorded 10 October 2026, 18:17 UTC. The subsequent qualification commit changes documentation only.

The standalone Pi three-dot menu in Native and Models section in Browser now open the selected conversation in the existing Harness. The private `inspection.open` RPC lazily starts the profile's existing loopback server; it never creates another SDK conversation owner or sends a prompt. The Browser may first create metadata for its own not-yet-created blank conversation. That is not an inference request. Browser Native Messaging preserves its browser-only conversation role; embedded SDK workspaces and viewed conversations cannot open standalone administration.

Each opening receives a fresh 256-bit read-only bearer, bound to exactly one conversation, with a four-hour hard expiry. At most 128 unexpired links coexist. Runtime shutdown revokes them; they are not written to the operator descriptor. The descriptor continues to hold the separate private operator link. Closing a tab does not revoke its link early. The server admits only the fixed history/model/queue/observation reads and a scoped live subscription. Conversation lists contain only the bound row; catalog choices are limited to its saved selection; profile directories and unrelated administrative capabilities are omitted. Wrong-conversation reads, mutations, settings/provider administration, prompts and approval responses are refused before Host dispatch. Read-only watches cannot keep pending approvals alive or replace an operator's watch, even with the same client identity.

The page removes the bearer fragment from visible browser history and retains it only in that tab's session storage, preserving the existing local-origin/CSP/referrer/cache restrictions. Mutating controls are hidden or disabled; both wide and narrow windows show a read-only cue. The current capture policy remains visible but cannot be changed here. Opening inspection does not enable payload capture. Context reports unavailable/disabled/expired coverage honestly and provides retained post-hook payloads through bounded reads. Copy, loaded-record search, paging, interval focus and inspection remain available. Full historical search and source provenance are still open.

Native captures controller/conversation identity and ignores replies after a context change. Invalid destinations are refused, and failed browser navigation reports an error. Browser refreshes its selected conversation, checks the standalone scope again after asynchronous work, and returns only tab/session/mode metadata to its panel. Fixed-shape Browser wire diagnostics retain no bearer link. Neither surface obtains the operator token. Existing chat layouts and selected owner releases, preferences, models, voice/GPU placement and DSH integrations remain intact.

Qualification uses disposable profiles, authored synthetic providers/pages, real Pi 1.1.0 SDK/IPC/HTTP, production Qt controls and a loaded Chromium extension:

- Source Node: **640 cases, 638 pass, two existing optional memory-engine skips**. Browser unit contracts: **116 pass**. Python/Qt: **864 cases, 827 pass, 37 existing skips**. No test failure remains in the final runs.
- New transport cases exercise restricted catalogs/lists, every mutating authority family, foreign history/observation/live requests, distinct operator/inspection watch identities, expiry and no approval ownership. Actual Pi starts without a Harness descriptor; opening creates its separate inspector link with zero provider requests. After a real read-tool turn, production Native menu mouse/keyboard events open the matching scoped history, reject stale/invalid replies and leave parent display/observations unchanged.
- Loaded Chromium drives the production Browser Models button through Native Messaging. The inspector defaults to Trajectory, removes the visible token, hides mutations, rejects altered RPCs/foreign reads, expands effective Context, checks its bytes against the synthetic provider's received post-hook request, reloads with the same restricted authority and sends no inference request. Native menu and **640×900 Context** screenshots are visually inspected. The read-only cue remains visible at narrow width.
- **60 staged cases pass** with bundled Node 24.19.0 in the ignored, unselected `outputs/harness-production-4`: runtime (49), owner (1), loaded Browser (1), draft/Native improvement (1), Native inspection (1), ws security (4), and rendered Harness Branch/Edit/prompts/reasoning (3). Both Pi and ws test roots select the production tree; Native imports staged application files. Changed source/compiled bytes match the candidate. No dependency was added; the existing **126 production package instances** and notice baseline remain.

Initial fixture failures are retained as evidence: an offscreen menu mouse selection closed without activating the action; actual Qt Return selection exercises the production action. The Context assertion first named an edited-away child input and then read visible text from collapsed details. It now expands the actual edited user message before checking visible content. A direct payload probe exceeded the existing 65,536-byte read limit and correctly received a refusal; it now pages within that limit and checks the HTTP result before reading. One staged command returned signal exit 143 after all 60 cases reported success; the cause was not captured. A complete subsequent run and final qualification after the narrow-window cue change both pass all 60 cases and exit normally. No timeout or transport bound was widened.

At the predecessor `fe8c7b6e973b1857342fab08f9cec9892033209f`, Mac 26 job [114275749723](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38073510871/job/114275749723) completes successfully. Its older `08db5ac` memory failure remains historical with an unproved sole cause. Twenty predecessor hosted checks have passed; Windows x64 [114276782076](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38073510876/job/114276782076) and ARM64 [114276781990](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38073510876/job/114276781990) were still live at this recording and were not blindly restarted. Fresh matching-source hosted, physical OS and installed acceptance remain required.

The complete accepted [P0/P1 migration](AUGMENTOR-HARNESS-MIGRATION.md) remains binding. Indexed history/provenance, embedded/live routing and command/resource composition, live memory, authoritative integration receipts, actual voice/audio, wiki/MCP, plans/jobs/delegation, Home/mobile/multiple windows and full platform/installed/update/rollback/privacy gates remain. Keep DSH available; do not merge/promote, select an owner release, retire DSH or mark the full migration complete from this inspection slice.


## Indexed Trajectory metadata and search

The candidate now searches retained Trajectory metadata beyond the initially loaded records. The JSONL source remains authoritative. An Augmentor-authored 40-byte-per-record offset index and checksummed manifest contain only sequence, offset/length, time, summary and source/index identity metadata. No text bodies, dependency or native addon are added. Valid persisted indexes provide binary-searched pages after reopen; missing, changed or damaged derived files stream a rebuild. Complete corrupt source records fail with their bytes preserved; incomplete tail recovery retains the prior contract. Derived bytes count against retention; payloads still expire before metadata, and journal eviction/clear removes its index while reserved sequences survive. See [the store contract](../packages/observation/README.md) and [RPC protocol](PROTOCOL.md#harness-observation-and-local-web-client--october-10-candidate).

Search accepts 256 characters and 16 whitespace-separated literal terms, matched case-insensitively against metadata JSON. It excludes saved payload bodies, native Pi history and the display journal. A call scans at most 1,000 records or 512 KiB, with a larger-first-record exception; result bytes retain connection headroom. Empty match pages still advance by their last scanned sequence. An oversized matching record produces an explicit error rather than disappearing. This is an offset index, not an inverted full-text index; a sparse search still scans candidate metadata within bounded calls. Initial rebuild and expiration rewrite still read the source. The 100,000-record evidence below does not establish million-record startup latency or representative live-provider performance.

The existing Trajectory search field now says **Search retained metadata**. It debounces input, continues bounded pages until 100 matches or the end, and displays loaded matches, searched count, older coverage and payload exclusion. **Load earlier** continues that search. The client's descending cursor gives a snapshot range; newer arrivals require a new search. Ordinary observations remain available to Context independently. Loading earlier results preserves the selected record/inspector and visible button identity. Conversation/query epoch guards discard delayed replies after switching. Short-window fixes keep the existing layout/control positions, allow outer pane scrolling, reserve ledger/sidebar height and wrap the coverage text. No new heading overlay remains.

Qualification on Linux source and the refreshed, unselected production stage:

- `observation-index.test.mjs` adds five cases. A separately authored 100,000-record journal tests seven-record pages from warm and reopened readers with a valid persisted index: their combined source reads stay below 4,096 bytes and whole-journal `readFileSync` is forbidden during paging. Original journal bytes stay identical. Tests also cover empty-page scan cursors, Unicode/literal terms, payload exclusion, damaged/missing/stale derived state, source replacement, response headroom/oversize errors, out-of-order expiry and clear/sequence preservation.
- `harness-index-chromium.test.mjs` drives the actual Pi owner, HTTP and production interface with 1,100 independently authored saved metadata records. The older café match is outside the initial 100; loading 200 matches preserves the actual selected DOM node; a real HTTP response held by the fixture cannot leak into a switched conversation. Original metadata bytes and selected model remain unchanged, no inference request occurs, and no browser/RPC error is observed. Actual pointer events pass at the initial 780×437 viewport. The short-window and 640×900 visuals are inspected in ignored `outputs/harness-proof/indexed-search-short.png` and `indexed-search.png`. Saved synthetic metadata does not claim executed tools or native chat history.
- Full source Node: **646 cases, 644 pass/two existing optional memory-engine skips**. Browser unit suite: **116 pass**. The final source process exits normally. Build/type/shader/design/version/whitespace and public-source boundary checks are recorded in the final qualification follow-up.
- Refreshed production stage: **61 pass**, normal exit, bundled Node **24.19.0**, staged Host/index/UI and existing locked dependencies. Actual runtime, owner concurrency, Qt/native bridge, loaded Browser, WebSocket and Harness branch/prompts/reasoning/search fixtures remain included. The stage is ignored and unselected. Native Python source did not change; the preceding 864-case Python/Qt qualification remains historical, supplemented by this checkpoint's actual Native integration fixtures.
- The first broad source run had **643 pass/one failure/two skips** and the first staged run **59 pass/two failures**. The owner fixture omitted the required observation protocol field; strict index validation rejected this synthetic record. Adding the field preserves the ownership assertion and original-byte check, and stderr/exit diagnostics now identify failed children promptly. The staged Undo pointer failure ceased after removing the new sticky heading; original control positions are preserved. Focused ownership/prompt/search and final broad suites pass without larger deadlines or bypassing pointer events. The small retention fixture now uses 12 rather than 16 metadata records within its unchanged 8,192-byte quota so derived bytes fit while the same payload-before-metadata assertion remains.

Previous pushed `da9beb1266c6c33bdddab20bddaf51e0552c9a1a` had 17 hosted successes, two downstream skips, two live Windows native jobs and one terminal Debian failure at this checkpoint's observation. [Debian 114281116507](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38075277032/job/114281116507) waited for reasoning settings while the actual Host still considered the chat running: queue Send can be enabled during generation. The loaded Browser fixture now waits for authoritative Host/selected-session idle before each settings open. Its existing refusal remains correct; no production reasoning policy or timeout changes. Focused/source/staged checks pass, but fresh matching-head hosted checks remain required. [Windows x64 114285195664](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38075277062/job/114285195664) and [ARM64 114285195633](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38075277062/job/114285195633) were live and were not blindly restarted. Both Mac jobs completed successfully at that previous head; the sole cause of the older Mac memory failure remains unproved.

The index/renderer contract is shared across Linux and macOS without a new OS adapter; common Node checks run in hosted platform workflows. Actual Linux Chromium/Qt and staged evidence does not substitute for Mac/Windows physical, filesystem, browser or installed acceptance. The full accepted [P0/P1 migration](AUGMENTOR-HARNESS-MIGRATION.md) stays binding: native/display history indexing, payload search and complete source provenance; embedded/live routing and command/resource composition; live memory; authoritative integration receipts; actual voice/audio; wiki/MCP; plans/jobs/delegation; Home/mobile/multiple windows; and complete platform/package/installed/update/rollback/privacy gates. Preserve DSH and owner installations/settings. This checkpoint does not qualify merge, release selection, promotion, retirement or full-goal completion.


Indexed-metadata qualification source: `4ccbe3fe2d6eec3a1f193166ad2d0cb2206a2f61`, recorded 10 October 2026, 19:03 UTC. The following qualification commit changes documentation only. Final build/type/shader/design/version and whitespace checks pass; the tracked/history public-source boundary includes the new files. Changed compiled index/store/Host and Harness/proof-script bytes match the refreshed ignored stage. Root package/lock/catalog and original selected DSH MIT notice match their prior reviewed bytes; no developer Browser dependencies enter the stage. This is a qualified source/staged checkpoint, not a selected or installed release.


## Indexed display history with original compaction semantics

Pi `session.history` now pages the saved display journal through a derived offset index, for both loaded and cold conversations. This avoids reading/compacting the entire journal for every inspection request. A private 64-byte index entry stores only original sequence, byte offset/length, event flags, user-group rank and compaction/visibility links; no prompt or answer text is duplicated. The checksummed manifest binds file identities, nanosecond change/modification times and sizes. Stable persisted indexes work after owner restart; missing, damaged or stale derivatives stream a rebuild. Owned abandoned index/manifest temporary files are cleaned, unknown lookalikes preserved, and complete corrupt source records fail with original bytes intact. Only the established incomplete-tail repair changes the display source. Reused/invalid display positions are refused before append.

The result still uses the existing `events`/`hasMore` shape and original sequence cursors. Compaction remains resolved before cursor filtering. A later final text reply suppresses its preceding contiguous deltas even when the cursor excludes that final reply. Empty final messages, interrupted partial output and tool boundaries retain the established behavior. Closed groups and empty-reasoning runs skip through index links instead of rereading every delta. User-group limits and the existing frame headroom remain; oversized original events fail explicitly. Startup recovery reads the final display record through the index rather than loading the whole projection; cold status append uses its last persisted sequence.

This is an inspection/paging optimization, not a second engine or a rewrite of Pi storage. The native SDK still owns resume, branch/edit and provider context. Native original files are never read or changed by this index. Conversational-memory initialization and exact branch/edit still rehydrate the full state they require; loaded display arrays remain for those operations. Native history indexing, payload search and complete provenance remain open. Display-derived files follow the existing private display-history lifecycle, separately from the observation store's 14-day/512-MiB diagnostic quota.

Evidence:

- Seven `display-history-index.test.mjs` cases compare pages against the established `historyPage` oracle across mixed tool/partial/empty-reasoning histories, sequence gaps, several group limits and cursors. A 100,000-record authored journal proves warm/reopened three-user pages consume under 8,192 combined source bytes, with whole-file reads forbidden during paging and the original source unchanged. A separate 96,002-record case proves long completed/empty-reasoning runs use under 8,192 combined index bytes. Other cases cover live closure across an older cursor, binary/manifest damage, missing/stale indexes, owned temporary cleanup, unchanged unowned files, frame-budget traversal, oversize errors, unsafe sequences and complete corruption versus incomplete-tail recovery.
- `pi-history-index.test.mjs` drives an actual IPC owner and public-SDK-authored native history for 2,000 saved dialogues/10,000 display records. A preload forbids whole-display `readFileSync` and measures streaming reads. Cold rebuild, warm earlier paging and a fresh owner using its persisted index match the original compaction contract; warm and restarted pages each read under 8,192 bytes. Original native/display files stay byte-identical; no provider request or active turn occurs. The native SDK writes synthetic saved messages; this is not live model execution.
- Existing actual Pi/Qt/loaded Chromium/Harness branch, prompt, reasoning, queue, inspection and restart tests exercise the changed Host across surfaces. Final source/staged counts, normal process completion and exact tested ref are recorded in the follow-up qualification.

The first full source run passed 652 cases/two existing optional skips; the first 62-case staged run had 61 passes and another immediate Undo-read failure. Removing the preceding checkpoint's sticky heading had not established its sole cause. The fixture now verifies pointer hit targets/click delivery and waits for the original draft and Undo cue to settle, then verifies typed input and the next Improve cue before clicking again. A later source run had 650 passes/two failures/two skips: the next slow-request check still raced input readiness, and the unrelated existing Codex bad-probe contract observed two requests instead of one. Focused checks pass after explicit input/cue postconditions and the correction below. Deadlines and production Pi authority are unchanged; incomplete diagnostics are not presented as proof of an earlier failure's sole cause.

That common regression revealed a real Codex connection-check continuation race: returning a rejection to an invalid synthetic tool call could let the app-server make another provider request before closing. The ephemeral compatibility check now terminates without sending that tool result, preserving the existing one-request refusal. [The Codex owning record](CODEX-INTEGRATION.md) records this small correction; source compatibility/cancellation/maintenance checks remain separate from Pi staged evidence and installed Codex qualification.

This implementation uses shared Node filesystem/crypto APIs and adds no OS adapter, dependency or native binary. Linux actual owner/Qt/Chromium proof does not qualify Mac/Windows physical filesystem/permissions/browser/installed behavior; POSIX mode checks do not prove Windows ACLs. Full accepted [P0/P1 migration](AUGMENTOR-HARNESS-MIGRATION.md) remains binding: native history indexing, payload search and source provenance; embedded/live routing and command/resource composition; live Hindsight; authoritative integration receipts; actual voice/audio; wiki/MCP; plans/jobs/delegation; Home/mobile/multiple windows; and all platform/package/installed/update/rollback/privacy gates. DSH and owner releases/settings remain preserved. This source/staged checkpoint does not qualify merge, selection, promotion, retirement or complete-goal status.


Display-index qualification source: `bce7f07dc69d1b1a1dd147e1436b1becb89110fc`, recorded 10 October 2026, 19:29 UTC. The following qualification commit changes documentation only. Final source: **654 Node cases/652 pass/two existing optional skips**; Browser unit: **116 pass**; focused display/legacy/actual-owner/Harness/Codex contracts: **19 pass**; refreshed stage: **62 pass**, bundled Node **24.19.0**. Source/staged/type processes exit normally. The fresh **864-case Python/Qt suite/827 pass/37 existing skips** covers unchanged Native source; the final JS/Codex/helper corrections are covered by final Node and staged fixtures, rather than falsely presented as a later Python rerun. Build/type/shader/design/version, whitespace and tracked/history public-source boundary checks pass. Compiled display/Host/Codex-check bytes match the refreshed ignored stage; root locks/catalog and selected original MIT notice bytes remain unchanged, with the existing **126-package** baseline and no Browser developer dependencies in the stage. This is not an installed/selected artifact.

At this recording, prior published `667939d8462f0219cb4457da03dca964564d1dab` has **20 hosted successes and two live Windows native jobs**: [x64 114293845868](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38078305698/job/114293845868), [ARM64 114293845778](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38078305698/job/114293845778). Mac and Debian passed at that preceding head. These handles were inspected as live and not restarted. New matching-head hosted, physical platform and installed gates remain required. Keep the full delivery scope intact.

## Recorded context composition boundaries

The October 10 follow-up adds independently authored `ContextProvenance` to the same Pi 1.1.0 `AgentSession`. A final named inline extension observes input after preceding SDK input handlers and the expanded run prompt/options after preceding `before_agent_start` handlers. The observer wraps the supported public `agent.transformContext` after the existing SDK, reasoning and steering integrations: snapshots surround their aggregate transformation without replacing its result. The public stream callback captures converted SDK context; snapshots around the existing payload callback capture in-place mutation or replacement before the final provider request. `model/request` retains its original effective-body contract. A separate `context/provenance` observation correlates to that request's ID and turn; no additional inference, authority method, headers or agent loop is introduced.

Snapshot names are `input`, `memory`, `preparation`, `resources`, `beforeTransform`, `afterTransform`, `sdkContext`, `beforeProviderHooks` and `afterProviderHooks`. Metadata reports each as `retained`, `disabled`, `too-large`, `invalid` or `not-observed`. Retained copies use the existing credential-field redactor and immutable JSON copies. Extra snapshot bodies have an aggregate **8 MiB serialized bound**, including reused run frames; this is separate from the existing request-body and parsed-event limits and is not a claim about exact resident heap use. No body is copied in metadata-only mode. A capture-off transition observed at a boundary discards prior bodies; turning capture on later does not recover them. The existing private observation retention, clear and bounded UTF-8 payload transport apply. Bodies may contain private user text despite credential-field redaction.

Input/preparation frames describe observed SDK hook calls, not proof that every submitted input was delivered. Run preparation and resource frames can be reused by tool continuations; per-request transform, conversion and provider frames are cleared after recording or assistant completion. Turn admission resets run frames. An adapter without the managed payload hook receives no invented request/provenance record. Disposal restores only still-installed public hooks and clears captured bodies. Inspection failures do not change memory composition or the returned context/provider hook result.

The memory producer records its exact returned context before appending it to the system prompt, its known `pi:<conversation>` source, text mode and `returned-context`, `empty-result` or `skipped-for-branch` status. Empty result does not distinguish disabled recall, an outage or no matching evidence. When both required bodies are captured, metadata reports whether that complete exact text appears in SDK system text and whether it appears in a string field of the effective provider body. This substring evidence establishes neither memory authority nor how a provider uses the text. No bank identifier/version, individual memory-item causality or source authorization is invented. Existing historical-evidence wording and memory budget/omissions are preserved in the captured return.

The resource catalog uses public loader records only: loaded skill names/paths, template names/paths/content hashes, context-file paths/content hashes and extension paths/registered tool names. Each category is limited to 256 entries, with total/omitted counts; tool-name lists have the same bound. No additional skill file is read. Loaded template/context hashes describe loader bytes, not current disk bytes, selected execution or model consumption. Run options expose the observed structured sections, selected tools, appended instructions and any opaque forced prompt. Aggregate before/after message comparison matches exact redacted JSON: changed messages appear as removed plus added, with original snapshot positions; metadata lists at most 256 positions per category while bodies retain the bounded snapshots. Native session/leaf references are observed at the request hook, not per-message lineage.

The Context view provides coverage and snapshot details alongside the unchanged complete provider input. Switching to an empty conversation now clears the preceding context immediately. Request/session epochs guard both payload reads, including late failures, so a prior composition reply cannot repaint another selection. The separate read-only inspector can read these records through existing scoped `observation.list`/`observation.payload`; it still cannot enable capture, submit input, alter settings, read a foreign conversation or own approvals. No control relocation is introduced.

`observation.describe.capabilities.contextBoundaries` advertises `augmentor-context-boundaries/1`, with explicit partial coverage. **`sourceProvenance` remains false.** Opaque handler attribution, per-message native lineage/indexing, full payload search, exact skill/template consumption/version provenance, before/after compaction lineage, transport retries and provider-side transformations remain unqualified. This component records supported boundaries; it does not complete the accepted provenance requirement.

The five focused contracts cover disabled capture and policy transitions, aggregate limits/invalid JSON/immutable copies, observational memory failures and skipped branch recall, hook composition/restoration and unsupported adapters, and a real public-SDK synthetic HTTP fixture. The SDK fixture compares captured effective bodies with received bytes, proves input/template expansion, a loaded but unconsumed skill body, memory presence then omission by an opaque override, aggregate omission and unchanged native originals. A real Linux Chromium/private-owner fixture verifies rendered details, exact received bodies, delayed request/foreign replies, empty-session clearing, scoped read-only access, reload and no inspection inference. It produces a 640×900 screenshot; it is not physical or installed evidence.

Initial GUI attempts exposed fixture readiness and same-origin hash navigation assumptions: the wait now permits document readiness within its existing deadline, and inspection opens a fresh document. The first broad source attempt had **660 cases/646 pass/12 failures/two existing optional skips**: system Python lacked QtTest and the GUI timed out at an exact-one-held-read wait. Final qualification uses the existing isolated QtTest interpreter; the delayed-read fixture accepts one or more pending reads and releases all while asserting no stale repaint. The initial held-read failure's sole cause was not captured. The initial full Python run had **864 cases/826 pass/one failure/37 skips**: invoking the interpreter through the spaced checkout made the authored synthetic Handy shebang unusable. The same recovery test passes through a spaces-free alias to that existing interpreter, followed by the complete successful rerun below. No Python/native production code, deadline, permission or provider request budget is changed.

This is shared Node/SDK/Harness behavior across Linux, macOS and Windows, with no new OS adapter, dependency or native binary. Linux Qt/Chromium fixtures do not establish physical Mac/Windows filesystem/browser or installed behavior. The full accepted [P0/P1 migration](AUGMENTOR-HARNESS-MIGRATION.md) remains binding: complete provenance/native indexing/payload search; embedded/live routing and resource composition; live Hindsight; authoritative integration receipts; actual voice/audio; wiki/MCP; plans/jobs/delegation; Home/mobile/multiple windows; and platform/package/installed/update/rollback/privacy gates. DSH, private/old work, selected installations and approved model/speech/GPU settings remain preserved. This checkpoint does not qualify merge, promotion, owner release selection, DSH retirement or full-goal completion.

Composition qualification source: **`1d8923586fe70e01a42f95bdbeb9d5fc0d5eca97`**, recorded **10 October 2026, 19:59 UTC**. The following qualification commit changes documentation only. Final source: **660 Node cases/658 pass/two existing optional memory-engine skips**; Browser unit: **116 pass**; focused observer/real SDK/rendered Context: **10 pass**; fresh Python/Qt: **864 cases/827 pass/37 existing skips**; refreshed unselected stage: **63 pass**, bundled Node **24.19.0**. Every final process exits normally. Build/type/shader/design/version, whitespace and tracked/history public-source boundary checks pass. Changed compiled observer/Host/memory and Harness bytes match the staged product; root locks/catalog and DSH/Adaptive/Pi selected MIT notices match. The existing npm inventory has **126 package instances**, and all three recorded native component hashes match. The source drivers are separate from staged Host/Pi/Native/Browser/Harness bytes; direct SDK unit fixtures are source evidence. The candidate is not selected or installed.

Preceding published **`08c13fe4bac63b5cbb4078e4ce3cf9704f518b6f`** has **17 hosted successes**, with no live or failed job at this observation. No job was restarted. New matching-head hosted and physical platform/installed acceptance remain required; prior unproved failure causes are not declared resolved by green runs.

## Runtime listener ownership — October 14

Two real-main fixtures reproduce losing a live Unix listener before this fix.
A process that misses a concurrent bind receives `EADDRINUSE`, but its failure
shutdown previously unlinked the winning process's socket. Separately, normal
shutdown closed/unlinked the listener before public SDK session shutdown finished;
a new process could enter while the old session was still draining. The original
simultaneous-launch test can then wait indefinitely for a follower that has become
a second owner instead of exiting. Hosted 60b7c54/Validate **38556138638** records
that case cancelled at its unchanged 20-second test deadline: **1,155 pass, zero
assertion failures, one cancelled, 23 existing skips**. The exact hosted
interleaving remains unobserved; controlled fixtures prove these independent
ownership violations without inferring a cause from a timeout alone.

The runtime now records its Unix socket's device/inode only after successful
binding. Shutdown and initialization-failure cleanup can remove only that recorded
socket, tolerating an already removed path and preserving a replacement path.
A bind loser never owns a cleanup target. The listener stays bound while the
Harness and SDK Host close; the existing closing flag rejects new work. It closes
after the loaded SDK owners/companions have settled, before remaining clients and
the matching socket/descriptor are released. No SDK-private field, second agent,
new lock service, dependency or UI change is introduced.

The controlled bind fixture uses only an independently authored, one-check public
Node fs preloader for its own temporary path, producing a real `EADDRINUSE` against
an actual listener. The draining fixture holds a real public `session_shutdown`
hook; a fresh follower must exit without becoming ready until that hook is released.
Neither starts a model request or reads an owner profile. The existing fresh-
launch/journal/protocol test remains, with all original deadlines/assertions.
Before the fix **one of three passes and two fail**; after it **three of three
pass**. The broader cohort retains native Qt, MCP managed reload/shutdown and
original Context contracts rather than substituting these small fixtures for them.

Socket cleanup identity applies to Unix platforms; Windows keeps its named-pipe
path and receives the same delayed listener close, without filesystem unlink.
Linux fixture acceptance does not establish physical macOS/Windows or complete
startup/crash/installed/update qualification. New-head hosted acceptance, broader
migration and public packaging gates remain open. No selected artifact, launcher,
owner review/draft, production service, model or speech configuration changes.

Qualification source: **737bdf92f3a4c8166c3600e5a0c3cf25c4bab6f8**. Strict check/build and
source/fresh ordinary **145/145 each across 23 files**, two workers, unchanged
deadlines and no skips pass. The cohort includes all three owner cases, managed
MCP wire/policy/shutdown and public-loader recovery, Host/native Qt lifecycle,
branch/cold persistence, memory/privacy/payload bounds and original Context.
All **908 compiled files** and the 23 selected test files match the ordinary
assembly; **155 production npm instances**, dependency bytes and bundled Node
**24.19.0** retain the preceding isolated base. The raw controlled pre-fix listener
stays alive while its path is removed; the final actual-connect assertion passes.
Public tracked/history source-boundary and whitespace checks pass. This source
fix is separate from the earlier real Playwright proof at 60b7c54/runtime 7b9a703.

The f98424b review process/root and installed 97897cf selection digest are
unchanged. The reference DSH-owned Playwright PID/arguments are unchanged; all
proof-owned browser/MCP/owner processes are terminal. Qwen and production memory
health return 200; Qwen retains two slots with **262,144** context each. No service
restart or model/speech/GPU setting occurs. New-head hosted and full migration/
installed/public-distribution gates remain open.

Other preceding 60b7c54 workflows: SDK platform **38556138697** passes;
Windows desktop **38556138822**, command **38556138802**, qualification
**38556138648** and macOS **38556138837** fail. This Linux listener correction
does not establish their causes or full new-head hosted/platform acceptance.

## Instruction source links — October 14

The managed context observer now adds an optional `instructionSources` snapshot
to each recorded request. It references text already retained under the public
Pi 1.1.0 `before_agent_start.systemPromptOptions` boundary: custom/forced/appended
instructions, custom sections, context-file content, prompt guidelines and tool
snippets/guidelines. JSON pointers lead to those captured values; SHA-256 hashes
identify the captured, credential-field-redacted text. Instruction bodies are not
duplicated and no extra file is read. The existing Host still disables automatic
context-file discovery; this observer does not grant or load resources.

Each retained row compares its complete literal text separately with the current
canonical SDK system state and the actual request API's recognized provider system
fields after payload hooks. Public `normalizeContext`/`getCurrentSystemPrompt`
replay excludes superseded system patches; user/assistant quotations, unrelated
metadata and fields belonging to another API cannot establish current system
presence. Results are `present`, `not-present`, `empty` or `unavailable`. Unknown
APIs, missing snapshots and malformed canonical SDK context remain unavailable.
This is literal text evidence: formatting changes can prevent a match, matching
text does not prove source authority or causal handler attribution, and observed
options can remain loaded while an opaque full-prompt override excludes them.

Context-file rows also link same-path entries in the existing loaded catalog.
A matching loaded-content hash, a changed hash, no listed source and unavailable
catalog are distinguished. Hash comparison is withheld when either relevant
snapshot reports credential-field redaction. Repeated identical text retains
separate source pointers and an explicitly retained-row-only candidate count.
Invoked skill bodies, generated SDK defaults and individual opaque handler
contributions remain outside these links. `sourceProvenance` stays **false**;
`instructionSourceLinks` advertises this narrower capability.

The annotation keeps at most **256 rows**, total/omitted counts and a **128 KiB**
serialized cap inside the existing **8 MiB aggregate** snapshot budget. Primary
request snapshots are saved first; annotation overflow cannot replace their
retained evidence. Capture-disabled and observed mid-request policy changes drop
these links with the existing diagnostic bodies. Existing retention, deletion and private-payload access apply. Content may contain
private text despite credential-field redaction. No native
conversation schema, prompt composition, memory policy or tool grant changes.
The strict provider-system predicate is moved unchanged into a shared pure helper;
core native-memory persistence keeps its independent failure policy.

The existing Context details list exposes a friendly label for the new snapshot;
original DSH/dashboard layout and controls stay intact. This is shared Node/SDK
behavior with no new dependency, copied supplier source, native component or OS
adapter. Synthetic SDK/HTTP, native Qt, Chromium and ordinary-tree evidence does
not qualify live/installed or physical Mac/Windows behavior. Full instruction,
resource and historical context fidelity, owner MX feedback and all remaining
[P0/P1/platform/distribution gates](AUGMENTOR-HARNESS-MIGRATION.md) remain open.
The separately running f98424b MX review and selected 97897cf installation are
preserved; this source checkpoint is not an installed update or DSH retirement.

Qualification source: **7b9a7037c3433f8ad25760c3bdd2a0f4182cd253**, product **0.2.13**, Pi **1.1.0**.
Strict check/build passes. Source core/native **130/130 across 14 files** plus
rendered Context **8/8 across six files** and a fresh ordinary tree **138/138
across the same 20 files** pass with two workers, unchanged deadlines and no
skips. All **908 compiled files** match; **155 production npm instances**, their
file bytes/paths and bundled Node **24.19.0** match the prior isolated base. The
actual SDK/received-HTTP fixture distinguishes a loaded file in the first system
request from the same options/catalog source omitted by a forced second prompt;
user/metadata quotations do not make it present. Original Context, branch/cold/
recovery, memory, wrapping, privacy and actual native controls remain passing.
The existing Context screenshot was visually inspected; its layout is preserved.

Before implementation, the expanded ten-case provenance test passes six and
fails four for absent source links. The first broader run passes 125/130 because
four Native children and their enclosing group lack QtTest under system Python.
The preserved final source/ordinary runs use the existing isolated
PySide6/shiboken/QtTest **6.8.2.1** interpreter; no test, deadline or assertion is
removed. Credentials, private logs and machine paths are excluded from source.
The unchanged generic recognizer body is compared directly with its former core
memory implementation; its existing ten-API shape, quotation and fail-closed
native-persistence checks pass. Running owner review and installed-selection
identity checks pass; production Qwen and memory health return 200, with no
configuration change or service restart.

Preceding public **b2fc5ce539acdaf333ed7a769735f29c95dd0304** / Validate
**38553019182** passes locked DSH SDK/core and later native/recovery/first-run,
inventory and extension-notice steps, then refuses the exact Office preferred-
source/full-engine-rebuild packaging gate; installed/browser package jobs are
skipped. SDK platform **38553019272** and Windows desktop **38553019231** pass.
Windows command **38553019198** and macOS **38553019369** fail; Windows
qualification **38553019429** is still running at this checkpoint. Retain their
prior failure histories; new-head hosted and wider installed/platform acceptance
are not inferred from local fixtures.

## Indexed native entries and canonical message lineage

The next Pi 1.1.0 checkpoint adds read-only `session.nativeHistory` and `session.nativeRead` to the existing owner. Managed conversation metadata resolves the original file; clients cannot supply a filesystem path. Loaded and cold inspection use the same independently authored `NativeHistory` reader without opening a new SDK session or running inference. Only version-3 native sessions are supported. Complete corrupt records, invalid UTF-8, unknown versions and orphan/duplicate identities are refused with original bytes preserved; an incomplete final record is reported without trimming or repairing the native file. A record above 64 MiB is explicitly refused. The public SDK parser and types are used without private imports, a fork or another agent loop.

Private derivatives in `<Pi state>/native-index/<managed-id>` contain a 240-byte entry row, a 48-byte sorted identifier lookup and a 40-byte hash/checksum per 64-KiB source block, plus a checksummed manifest. They retain identifiers, parent positions, original byte ranges, timestamps/type/role, rolling ancestry hashes and canonical original-entry hashes; no original message body is duplicated. The host caches at most 32 helpers and keeps no persistent descriptors. These indexes are conversation-storage derivatives outside the diagnostic observation quota; clearing diagnostic capture does not delete original conversations or this metadata. Missing/damaged/stale derivatives stream a rebuild and clean only their exact owned temporary names. Initial/stale rebuild still scans the complete source and holds O(entries) metadata plus at most one bounded record for parsing/sorting; large live rebuild latency and SDK resume performance are not qualified.

Metadata pages default to 50 entries and accept 1–200. Signed cursors bind the original native session, selected leaf/ancestry and next entry; appending another branch preserves an unchanged historical cursor. Metadata verification reads the header block and the first/last blocks of the selected leaf and returned entries, de-duplicated within that call. `coverage.verification` and `sourceBytesRead` describe this boundary. This does not rehash every intervening ancestor or every middle byte of a large record on each page. The ancestry hash describes the indexed snapshot. Bounded original excerpts verify every source block they return, independently of filesystem timestamps, and return `entryHash` and `pathHash` for continuation guards. When a verified source block changed, the derivative rebuilds once; an expected entry/ancestry hash then refuses changed content. A 65,536-byte read can verify the header plus at most three excerpt blocks. Unicode cursors and copy labels retain complete-character boundaries.

Opt-in context capture adds `nativeLineage` within the existing aggregate 8-MiB snapshot budget. The public `SessionManager.buildSessionProjection()` supplies original entry IDs/parents/types, canonical original-entry hashes and per-entry canonical message projections. Exact redacted JSON matches link before-transform message positions to those projections. Identical projections report every candidate as ambiguous; unmatched messages stay unmatched. Omitted or edited entries retain their source identities and projected-message counts; comparison with public `sessionEntryToContextMessages()` describes canonical projection changes. Compaction sources use the SDK's current projection rather than inventing sources from summarized-away inputs. This is a canonical snapshot match, not opaque handler causality or complete compaction lineage. `sourceProvenance` stays false, and `nativeEntryLineage` advertises the precise partial contract.

The existing Context inspector exposes saved-entry metadata, bounded original excerpts and captured-source links. A recorded-source link sends its captured canonical `entryHash`; subsequent chunks carry both returned hashes. Selection remains visible while replacing the bounded metadata page, and request/session epochs reject stale pages, excerpts and errors. The source picker lists at most 200 captured sources; ancestry pages provide further browsing. Whole original entries and partial excerpts have distinct copy labels. Original conversation bytes can be read even when diagnostic capture was off: they are saved history, not an invented historical effective provider request. Diagnostic credential redaction does not redact the original conversation store; neither observer nor reader records request headers. The separate read-only bearer permits only the selected conversation's reads and retains its existing refusal of mutations and foreign sessions. Approved control placement is preserved.

Evidence includes seven native-index contracts: 100,000 independently authored records with bounded warm/reopened block reads, unchanged originals and no plaintext bodies in derivatives; signed ancestry paging and deterministic same-stamp rewrites; damaged/missing derivatives and owned cleanup; large Unicode originals and exact reconstruction; refused formats/corruption; the 64-MiB record limit; and a changed middle block refusing the previously recorded entry hash. The actual IPC owner pages 2,000 public-SDK-authored saved dialogues after restart with whole-file reads forbidden, bounded source verification, unchanged native/display bytes and no inference. Real SDK/provider tests establish canonical source matching, edited/omitted projections, compaction and ambiguity. Actual Linux Chromium/private-owner tests open recorded-source links, page originals while retaining selection, check narrow-width overflow, reject foreign reads and reload without inference. After clearing all diagnostic records, the same read-only Context view still pages and reads the saved native original; an empty conversation immediately clears prior details while offering explicit saved-history inspection. Synthetic inputs establish these contracts; live providers and installed/physical OS use remain separate.

The first full run had 670 cases/667 pass/one failure/two existing optional skips. A same-size rewrite escaped the timestamp-only check. An independent reproduction observed changed bytes with exactly identical nanosecond mtime/ctime. Source-block hashes correct that demonstrated failure; the final regression deterministically supplies colliding source stamps and verifies both small-file cursor refusal and a changed large-record middle block. Warm metadata now verifies bounded source blocks rather than claiming zero source reads. No sleep, deadline increase or owner-authority change hides the failure.

Shared Node filesystem/crypto APIs and public Pi projection APIs introduce no OS adapter, dependency, native component or new copied upstream source. Original selected DSH/Pi/Adaptive MIT notices remain. Linux fixture results do not establish physical Mac/Windows permissions, filesystem behavior, clipboard or installed update acceptance. The full accepted [P0/P1 migration](AUGMENTOR-HARNESS-MIGRATION.md) remains binding: full causal context provenance, payload search and representative performance; embedded/live routing/resource composition; live Hindsight; integration receipts; actual voice/audio; wiki/MCP; plans/jobs/delegation; Home/mobile/multiple windows; and all platform/package/installed/update/rollback/privacy gates. DSH, private/old work, selected releases and approved model/speech/GPU settings remain preserved. This checkpoint does not qualify merge, promotion, owner release selection, DSH retirement or full-goal completion.

Native-entry qualification source: **`e0101c734114730393c9bfeba84d9a8825943cd6`**, recorded **10 October 2026, 20:47 UTC**. The subsequent qualification commit changes documentation only. Final source: **671 Node cases/669 pass/two existing optional memory-engine skips**; focused index/SDK/owner/inspector contracts: **22 pass**, with the later diagnostic-clear UI addition covered again by actual Chromium and the final full suite; refreshed unselected stage: **63 pass**, bundled Node **24.19.0**. Every final process exits normally. Earlier in this same checkpoint, unchanged Browser source passed **116 unit cases**, and unchanged Native Python passed **864 cases/827 pass/37 existing skips**. Those runs precede the final Node index/hash/UI corrections; final source/staged fixtures cover the corrections rather than presenting those earlier runs as later reruns.

Build/type/shader/design/version, whitespace and tracked/history public-source boundary checks pass. **82 compiled runtime/Harness files** match the stage; package/lock/catalog and selected DSH/Pi/Adaptive notice bytes match the preceding reviewed source and their actual staged paths. The first notice probe incorrectly expected a source `packages/…` path; the staged notices live under `dist/…`, whose bytes are verified. Existing **126 npm package instances** and all **three native-component hashes** remain. No Browser developer dependencies enter the candidate. Source drivers remain separate from staged product bytes; direct SDK unit cases are source evidence. The candidate is unselected and not installed. Ignored `context-composition.png` and `native-history.png` are visually inspected at 640×900, with wrapped metadata controls, selected original and visible read-only cue.

Preceding published **`a86f06af8f3012ab01fc648f963b33e713bde661`** has **21 hosted successes and one verified-live Windows ARM64 native-runtime job** at this observation: [114301867753](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38081973041/job/114301867753). Windows x64, Mac and Debian have passed at that preceding head. No job is restarted. Fresh matching-head hosted, physical OS and installed/update/rollback acceptance remain required. Full P0/P1 scope and DSH retention remain binding.

## Retained diagnostic payload search

`observation.search` now searches retained diagnostic metadata, captured payloads, or both. The existing `observation.list(query)` keeps its metadata-only contract. Search accepts 1–256 characters, at most 16 whitespace-separated literal terms and 1–100 results. Every term must occur in the selected scope; combined scope can satisfy terms across metadata and a payload. Matching uses per-code-point lowercase with final-sigma normalization; there is no accent normalization, regex interpretation, JSON semantic decoding or external attachment search. Payloads are the already captured, credential-field-redacted serialized JSON snapshots. Native/display original history and uncaptured historical effective requests are outside this search; full original-history search remains open.

Authenticated cursors bind conversation, exact query, scope, initial retained sequence ceiling and current record/content identity. They contain positions, hashes and term masks, with no payload text or preview. A private stable key allows progress across owner restart; queries are not persisted in indexes or a search log. New arrivals are excluded from an existing search range. Missing/expired records can disappear during retention, so the range is not an immortal snapshot. A changed current record, altered cursor or foreign conversation/query/scope is refused. Empty result pages and partial large-payload pages carry progress rather than implying no match.

Each call visits at most 1,000 metadata records or 512 KiB of metadata, with the established single-large-record exception, and verifies at most 512 KiB of payload source blocks while searching. A private derived 40-byte hash/checksum per 64-KiB payload block and a checksummed manifest bind to the captured whole-body SHA-256. Derivatives contain no payload text or search terms. Initial/missing/stale/damaged index rebuild streams one payload of at most 32 MiB and checks its complete recorded hash; this work is reported separately as `indexBuildBytesRead`, outside the bounded search scan. At most one body-index rebuild is initiated per search call. The associated forced retention recheck can also inspect the observation directories. No inverted word index is claimed: sparse searches still scan retained candidates, and first-use/rebuild latency and representative live performance remain qualification work.

The scanner overlaps the prior 1,024 bytes, trims only incomplete boundary characters and carries matched-term masks between calls, so terms split across blocks and terms far apart can match without concatenating a large body. Every searched block is checked even if source timestamps collide. Missing/disabled/oversized/invalid capture states and missing/changed/unreadable bodies are returned as reason counts; these are coverage gaps, not negative evidence about omitted bodies. Metadata-only matches need not inspect a payload. Result metadata and a bounded matching excerpt fit the existing transport headroom; the excerpt can show one matched term without claiming all terms are nearby.

Optional `observation.payload(sha256)` now verifies excerpt blocks against that captured snapshot. Harness Context and selected structured records send their known hashes; full payload reads from a search result carry its captured SHA through every chunk. Legacy callers without an expected hash keep their former byte-read contract. Changed verified bytes are refused and left intact. Lazy indexes count against the existing diagnostic quota, disappear with payload expiry/eviction/clear, and clean only exact owned temporary names; unknown lookalikes survive. No capture, inference, tool replay or source-file repair is introduced by searching. The separate inspector permits search only in its selected conversation and cannot enable capture or mutate the owner.

Trajectory adds a scope selector beside the existing search input, preserving Metadata as its default. Payload matches survive the client's metadata filter, carry a visible label and open a bounded match excerpt first; **Read full retained payload** explicitly loads the original retained JSON. Coverage distinguishes records without captured payloads from expired/unreadable payloads and reports continued progress. Existing virtual rows, selected inspector/button identity and query/conversation epoch guards remain. A delayed real payload-search response cannot populate a different conversation. The 640×900 layout wraps coverage and controls without horizontal overflow; Native/Browser reach this same conversation inspector.

Evidence: eight independently authored payload contracts cover scope/combined terms and redaction, multi-megabyte Unicode and split-character matches after reopening, authenticated snapshot cursors, deterministic same-stamp content corruption, capture/missing states, derivative damage/owned cleanup/quota/clear, sparse empty pages and removal mid-search, and age expiry. The actual IPC owner resumes a partial megabyte-payload search after process restart with whole-source `readFileSync` forbidden, persisted indexes, bounded verified reads, unchanged native/display/diagnostic/body bytes and no inference. Actual Chromium/private-owner tests search a three-megabyte captured fixture older than the initial metadata page, render a bounded excerpt, request hash-guarded full JSON, preserve selection, reject stale foreign replies and check narrow-width overflow. The actual read-only inspector accepts its scoped search and refuses foreign search. Synthetic captures are identified as fixtures rather than invented execution or live provider evidence.

An initial 12-case focused run had 11 passes and one fixture failure: it expected the first search page to contain a match, although the newer unmatched payload's initial index build correctly ended that page. The fixture now collects resumable pages. Review also found expiry could encounter an index already removed with its body; owned orphan cleanup now tolerates that exact already-removed file, and an age-expiry regression passes. No deadline, authority, provider retry or owner setting is changed.

This is shared Node/SDK/Harness behavior with no dependency, new native binary or copied upstream/private source. Linux fixtures do not qualify physical Mac/Windows filesystem/permissions/clipboard or installed releases. Full P0/P1 remains binding: complete causal context provenance and full original-history search/performance; embedded/live routing/resources; live Hindsight; integration receipts; actual voice/audio; wiki/MCP; plans/jobs/delegation; Home/mobile/multiple windows; and platform/package/installed/update/rollback/privacy gates. Preserve DSH, private/old work, selected releases and approved model/speech/GPU settings. This checkpoint does not qualify merge, promotion, owner release selection, DSH retirement or full-goal completion.

Payload-search qualification source: **`ffa903ca6efce71e66749bd24bc79b655209a347`**, recorded **10 October 2026, 21:08 UTC**. The subsequent qualification commit changes documentation only. Final source: **679 Node cases/677 pass/two existing optional memory-engine skips**; final focused payload/index/legacy/actual-owner suite: **20 pass**; refreshed unselected production stage: **63 pass**, bundled Node **24.19.0**. All final processes exit normally. The earlier **24-case** focused run includes actual Chromium/server checks before the final sigma/coverage-label/age/restart additions; the final full source/staged runs cover those additions. No new Browser/Native Python source change is made; preceding checkpoint's 116 Browser passes and 864 Python cases/827 pass/37 skips remain scoped prior evidence, while final source/staged Qt/loaded-Browser fixtures exercise this changed owner.

Build/type/shader/design/version, whitespace and tracked/history public-source boundary checks pass. **94 compiled runtime/observation/Harness files** and the synthetic fixture driver match the staged tree. Root package/lock/catalog and actual staged selected DSH/Pi/Adaptive MIT notices match the preceding reviewed source. The existing **126 npm package instances** and **three native-component hashes** remain unchanged; no Browser developer dependencies enter the stage. The actual 640×900 payload-search screenshot is visually inspected with wrapped controls/coverage, a marked body match and bounded excerpt/full-read controls. Confirmed ephemeral fixture brokers exit before the temporary interpreter alias is removed. Source drivers and direct SDK/unit evidence remain separate from staged product bytes; no candidate is selected or installed.

Prior published **`ae451c806b389332fda3a82be38f4e71af7f9486`** has **19 hosted successes and three verified-live jobs** at observation, with no failure: [Windows x64](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38085178505/job/114310803677), [Windows ARM64](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38085178505/job/114310803723), [installed-packages](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38085178542/job/114312472996). These handles are inspected without restart. Fresh matching-head hosted and all physical/installed/update/rollback gates remain required. Every full P0/P1 requirement and DSH retention stay binding.

## Saved Pi and raw display original search

`session.originalSearch` now searches managed conversation originals independently of diagnostic capture. Pi scopes are the selected ancestry and every accepted entry in the same saved Pi file, including other branches and originals omitted by native context edits. The separate display scope searches serialized raw events, including finalized-away streamed fragments and original submissions. Display results use actual sequence IDs, with no invented time or Pi ancestry. The host resolves each source from owned session metadata/state; caller paths are never accepted. `session.originalRead` returns bounded raw serialized excerpts, source identity and both canonical entry/ancestry hashes. Optional expected identities/hashes guard opening a result and each subsequent chunk. Complete corrupt records and incomplete tail bytes are preserved; this inspector does not invoke Chat's tail-repair or compaction reader.

Matching follows the existing literal scanner: 1–256 characters, at most 16 whitespace-separated terms, per-code-point lowercase and final-sigma folding. All terms must occur in one serialized record. Regex, accent folding, semantic JSON-string decoding and external attachments are excluded. A 1,024-byte overlap, complete UTF-8 window boundaries and carried term masks support split characters and far-apart terms. The bounded preview may show one term without claiming that all terms are nearby. Empty pages and partly scanned originals expose continuation rather than a definitive negative result.

Authenticated cursors bind source/conversation/query/scope, the chosen anchor range, next original identity, byte offset, term mask and canonical entry hash. They resume after owner restart and exclude later appends. Selected ancestry uses its rolling path hash; all-entries uses a rolling accepted-record prefix hash to detect rewritten branches when derivatives rebuild. Actual searched blocks are checked even when timestamps collide. Range metadata is indexed evidence, not fresh verification of every unsearched byte on every call. Rewritten source blocks trigger rebuild and refuse stale ranges/expected hashes. Page and search cursors have distinct kinds, while historical page cursors remain accepted within their original contract.

Private v2 derivatives use 272-byte entry rows, 48-byte identifier rows and 40-byte hash/checksum rows per 64-KiB original block. They contain offsets, IDs/type metadata and hashes, without message bodies, query text or excerpts. Existing v1 derivatives rebuild from the original and preserve their compatible key; source bytes remain untouched. The scanner visits at most 1,000 records and verifies at most 512 KiB of source blocks per call, including header/anchor checks. First/missing/stale/damaged index rebuild streams the full saved source and uses O(entries) metadata; each original is limited to 64 MiB. Its source reads are reported separately as `indexBuildBytesRead`. This is no inverted word index or representative large-history performance claim. Display derivatives are separate from Chat's compaction index; both caches retain at most 32 managed readers.

Context adds a search field and scope selector within the existing saved-original section. Search and Continue explicitly advance bounded pages. Coverage names the actual source, searched records, partial/tail state, verified scan bytes and any initial rebuild reads. Selecting a result opens a source-labelled original with hash-guarded Previous/Next excerpts and copy labels that distinguish excerpts from whole entries. Completed selection survives paging/query changes; a cancelled pending read restores working navigation on the prior excerpt. Query/source/conversation epochs drop delayed replies, and foreign source identities are refused. Standalone Native/Browser reach this same read-only inspector; no model request, capture enabling or tool replay occurs.

Eight independently authored pure contracts exercise v1 derivative/key/legacy-cursor migration, public-SDK branches/context-edited originals, snapshot/cross-scope cursor refusal, rewritten unrelated ancestry, partial megabyte Unicode searches after reopen, uncompacted display records, sparse 1,200-entry progress, preserved tails/corruption and same-stamp source changes. Five UI contracts include legacy source pages, partial Continue, all scopes, original/hash identities, delayed query/source/conversation replies and restored navigation. Actual private IPC adds three-megabyte native and finalized-away display originals, forbids whole-source reads, resumes both partial scans after process restart, checks reported build/scan bytes and unchanged native/display/diagnostic/body bytes, and records zero inference. Actual Chromium drives all scopes and original reads, holds real HTTP search/read replies across changes, rejects foreign read-only requests, retains originals after diagnostic clearing and verifies 640×900 overflow. The saved-original screenshot is visually checked after waiting for the actual scroll paint.

Initial integration failures are retained as fixture evidence: an oversized unknown display event correctly hit Chat's connection limit, a selector expression had invalid quoting, a pre-reload fetch hook was unavailable, and the fixture's arbitrary 20-page cap underestimated repeated verified header/anchor overhead. The raw test now uses a legitimately compacted streamed delta, reinstalls hooks in the loaded document, and bounds pages from fixture size while asserting cursor advancement and unchanged per-call byte limits. An existing 100,000-entry metadata bound is adjusted for v2's additional 32-byte prefix hash, still measuring bounded actual reads. No production deadline, retry, permission or owner setting is changed.

This shared Node/SDK/Harness change introduces no dependency, native binary or copied upstream/private source. Full P0/P1 remains binding: complete causal provenance; cross-conversation/legacy/attachment search and representative performance; embedded/live routing/resources; live Hindsight; authoritative integration receipts; actual Resonant Voice/audio; wiki/MCP; plans/jobs/delegation; Home/mobile/multiple windows; and complete platform/package/installed/update/rollback/privacy acceptance. Preserve DSH, private/old work, owner-selected releases and approved model/speech/GPU placement. This checkpoint does not qualify merge, release promotion, DSH retirement or full-goal completion.

Saved-original qualification source: **`861c553f8c7b2c1d36792749948a38d6d2d79e42`**, recorded **10 October 2026, 21:43 UTC**. The following qualification commit changes documentation only. Final source: **690 Node cases/688 pass/two existing optional memory-engine skips**; focused pure/UI: **20 pass**; actual IPC/Chromium pair: **two pass**; refreshed unselected bundled-Node-24.19.0 stage: **63 pass**, plus one final staged Chromium case after adding the scroll-paint assertion. All final processes exit normally. No Native/Browser Python/extension source changes are made; preceding 116 Browser passes and 864 Python cases/827 pass/37 skips remain explicitly scoped prior evidence. Current source/staged Qt and loaded-Browser fixtures exercise the changed owner.

Build/type/shader/design/version, whitespace and tracked/history public-source boundary checks pass. **98 compiled runtime/observation/Harness files** and the synthetic fixture driver match the stage. Root package/lock/catalog and staged original selected DSH/Pi/Adaptive MIT licenses are byte-identical to the preceding reviewed source. **126 production npm instances** and the staged Node/photon/esbuild hashes match their unchanged inventory. No Browser developer dependency enters the stage. The actual 640×900 saved-original search image is visually inspected with wrapped controls/coverage, source-labelled results and original selection. Confirmed fixture processes exit and the temporary interpreter alias is removed. No owner release is selected or installed.

Prior published **`30ab1e0838106779785af91768bbd5614e69e761`** has **21 hosted successes** and one registered in-progress [Windows ARM64 native job](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38086507570/job/114315514290) at observation, with no failure or restart. Fresh matching-head hosted checks and complete physical/installed/update/rollback/privacy acceptance remain required. Every full P0/P1 gate and DSH retention stays binding.


## Managed MCP and preserved tool originals

Tested implementation source: **`fcdbf3ae66aa522a3c09b12e1b1ba8c6b2b2e848`**; qualification recorded **10 October 2026, 22:37 UTC**. The subsequent qualification commit changes documentation only.

The Native Pi owner explicitly binds the pinned Pi 1.1.0 built-in MCP, tool-search and codemode extension factories through `DefaultResourceLoader`. Each conversation retains its existing `AgentSession`; SDK transports, discovery, nested execution and usage remain owned by that session. Browser-only conversations do not load MCP configuration or grant desktop/server authority. The runtime source checkpoint added no dependency, copied upstream/private source or selected release. Its original bundled-codemode engine exclusion and temporary probe below are historical: the subsequent [paired QuickJS rebuild](QUICKJS-ENGINE.md) supplies the minimal engine through normal staging. The later [HTTP dispatch guard](MCP-TRANSPORT.md) uses the public transport factory to prevent a failed dispatched action from being resent after expiry/auth/redirect responses, preserves concurrent receipts and records bounded private `augmentor-mcp-transport/1` native originals. Its public transport dependency was already locked; selected config-resolution MIT source retains attribution. Live/installed MCP and full release acceptance remain open.

Configuration lives in the managed profile's `agent/mcp.json` (under `AUGMENTOR_PI_CONFIG`). Only this explicit file and approved extension registrations are admitted; project `.pi/mcp.json` and another Pi installation's default files are excluded. Example structure:

```json
{
  "mcpServers": {
    "catalog": {
      "command": "/absolute/path/to/approved-mcp-server",
      "args": [],
      "exposure": "deferred",
      "timeout": 30
    }
  },
  "augmentor": {
    "readOnlyTools": ["mcp__catalog__search"],
    "retainServerLogs": false
  }
}
```

The SDK validates server settings and supports stdio, streamable HTTP, environment substitution, exposure overrides and disabled servers. The owned file is limited to 1 MiB/64 servers; read-only declarations to 256 exact registered names. Invalid top-level configuration admits no configured server and emits a sanitized warning; per-server registration failures are isolated. Missing, empty, malformed and disconnected configurations leave ordinary chat available. Native builtin tool selection uses the SDK's modifier form with `noTools: 'builtin'`, allowing dynamically registered direct/deferred tools to activate without admitting additional builtin executors. Browser retains its fixed allowlist. Codemode/tool-search remain inactive with no configured exposure requiring them.

An owner configuration authorizes connection/initialization and configured server processes. Remote `readOnlyHint` does not grant tool authority. Only exact owned `readOnlyTools` entries that actually exist in the SDK catalog bypass mutation approval. Discovery/resource reads and codemode's outer container are read effects; each nested executable call still crosses the actual policy and action ledger. SDK remote servers, their endpoints and their own telemetry remain separate from Augmentor's disabled install telemetry, analytics and cache warming. This is application policy, not an OS/network sandbox.

The first actual wire test exposed a lost-acknowledgment mutation being dispatched twice: SDK nested calls reached extension permission handlers but bypassed the outer Agent ledger hooks. `PiExecution` now composes the public exported `ExtensionRunner.emitToolCall`/`emitToolResult` methods for parent-correlated calls, in addition to the existing Agent hooks. Admission occurs after argument and permission handlers; outcomes are recorded before result-transform handlers. Cancellation and steering are checked before and after awaited preparation. Recovery reserves running/unknown changes and refuses duplicate dispatch. A misleading success transform cannot turn an uncertain executed mutation into confirmed success. The execution extension registers transparent call/result handlers so the SDK cannot skip these emitters when optional feature handlers are absent. Wrapper restoration respects later owners. This pin-specific public-emitter behavior must be requalified on SDK upgrades.

`session.mcpInfo` returns a catalog-only snapshot for an already loaded Native conversation. It accepts no client path and does not load/connect a cold owner. It exposes server identity/enabled/transport/exposure, registered and declared tool names and exact read-only declarations; it excludes URLs, commands, arguments, environment, headers and credentials. Public SDK namespaces associate shortened/hashed tool names with their server. At most 64 servers/256 tool names are shown globally, with explicit omission counts. Availability means the binding exists, not that a service connection is healthy. Scoped read-only Harness inspection permits this method only for its selected conversation.

The runtime sets the SDK's supported `PI_CODING_AGENT_DIR` to the same managed agent directory, including SDK OAuth state/locks. Actual OAuth sign-in, refresh and Native/Harness account controls remain unqualified. The SDK retains its own read-request/transient and HTTP session-expiry reconnect behavior; auth revocation, expired-session/tool retry and dropped-stream failure cases still need representative transport acceptance. Provider retry settings and the outer action ledger do not replace that SDK transport policy. Codemode uses `models: false`; the current MCP client does not implement server model sampling. The actual fixture's `sampling/createMessage` request receives method-not-found and causes no model request. No implicit model selection or additional agent loop is introduced.

Server logs are discarded by default through the platform null sink. Explicit `augmentor.retainServerLogs: true` uses private `state/mcp-logs/<sessionId>.log`; the SDK rotates at 5 MiB with a `.1` predecessor. These optional logs are outside diagnostic quota/clearing and can contain whatever the configured server emits. Unix fixture permissions are 0700/0600; physical Windows ACL and installed platform acceptance remain open. Runtime shutdown emits the public `session_shutdown` event before disposal so SDK clients and actual stdio children close with their owner.

Pi's nested-call summary retains bounded arguments/status, not full results. The MCP adapter also shortens model-facing text above 20 KiB and its full structured result is not persisted in ordinary tool-result messages. Augmentor therefore saves native `custom` entries of type **`augmentor-tool-original/1`** for nested results and root MCP results, independent of diagnostic capture. They contain actual post-call-hook input, parent/call identity and a copied result before result handlers/image normalization, including available structured content, images, details and usage. Boundary labels distinguish root and nested SDK results. This is an SDK result snapshot: MCP adapter conversion already occurred, remote `_meta` is excluded, and exact transport bytes are not claimed. Native custom evidence is not injected into model context or counted again as usage.

Each JSON snapshot is limited to 63 MiB, leaving envelope room beneath the native index's 64 MiB record limit. Oversize/non-JSON values get an explicit small coverage-gap entry; native storage errors get an unavailable observation. Originals follow native history lifetime, not diagnostic retention. `tool_result_excerpt` lists these entries, reads only the selected branch, and uses full MCP structured text when available rather than its shortened model-facing text. It retains the existing literal/Unicode/2,048-code-point and binary-withholding policy. Raw native/indexed original inspection retains images and the complete saved JSON; ordinary display images show a truthful omission notice. SDK full-output temp files remain private SDK artifacts outside diagnostic/native quotas; no new arbitrary-file inspection endpoint is added.

Qualification: final source **693 Node cases/691 pass/two existing optional skips**; final focused source **25 pass**, plus the final updated MCP wire case **one pass**. Actual private IPC, stdio/HTTP fixtures and synthetic provider cover direct/deferred/codemode/resources, owned environment auth, disabled/project exclusion, misleading read hints, one-time nested approvals, Stop before approval and during direct/nested requests, post-hook argument identity, raw failure before a misleading transform, single lost-ack dispatch during recovery, default/opt-in private logs, a 600-tool deferred catalog with hashed names, malformed/unavailable config and child shutdown. Full MCP text is recovered through the actual model-issued excerpt tool after SDK shortening. Capture-off nested originals, images and structured data survive diagnostic clearing and cold restart with no server connection or inference. Pure tests separately cover branch refusal, mutation-resistant snapshots and oversize/non-JSON gaps. This does not establish representative live search, Playwright/Comfy/Blender/Unreal, OAuth or physical platform acceptance.

The initial broad run used system Python and failed QtTest imports; the corrected run uses the existing isolated QtTest interpreter through a temporary spaces-free alias. A fixture initially addressed a nonexistent policy RPC and wrong turn-end envelope, and later used an out-of-range observation limit. The full structured MCP result is a `CallToolResult` envelope; the original assertion was corrected to inspect its nested server `structuredContent`. These are retained fixture failures, not claims of production fixes.

Historical execution probe at the runtime checkpoint: distribution policy removed `quickjs-wasi` 3.6.2 native assets. The ordinary Node 24.19.0 stage had **63 passes/one MCP failure** because codemode could not resolve `quickjs.wasm`. A diagnostic-only overlay of the exact excluded **637,405-byte** engine, SHA-256 **`d4c9375f2b1ca4dc95f72c8aa2982a7a9951ac8011490d79c6582df732b4bbd9`**, produced **64 passes** including the actual MCP wire/Native/loaded Browser/Harness/ws suite. The overlay was removed in `finally`; the original exclusion and three-component native inventory were restored and hashed. That proved the execution dependency, not complete native source/notices or reproducible-build provenance. **107 runtime/observation/Harness files** matched that unselected stage; **126 named npm instances**, root locks/catalog and selected MIT notices remained unchanged. No new binary was admitted by that runtime slice. The [minimal-engine checkpoint](QUICKJS-ENGINE.md) replaces this historical packaging limitation with a recorded source rebuild and a normal-stage pass.

The pinned [QuickJS-WASI 3.6.2 release](https://github.com/vercel-labs/quickjs-wasi/releases/tag/quickjs-wasi%403.6.2) and [source Makefile](https://github.com/vercel-labs/quickjs-wasi/blob/5a7a0eeda87c99542f8cf3095b6d61ecfa755977/Makefile) are retained upstream evidence. The Makefile requires WASI SDK 32; the README's v30 example was not build evidence for this asset. The [new engine guide](QUICKJS-ENGINE.md) records the resolved source/static-notice coverage, verified SDK inputs, common staging and strict native inventory. Optional WASM extension binaries remain excluded unless separately required and qualified. Copying the package's MIT license alone does not qualify that static closure.

Prior published `bb5afbafdcffc3a0242f2698a60dd46eb865721e` has a terminal [Debian rendered-context failure](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38088759597/job/114320934869), at a real pointer hit assertion after scrolling, with sole cause unproved. The current fixture centers the control, awaits two painted frames, re-resolves the live element and still asserts the actual hit before CDP pointer events. Actual source and overlaid staged visual cases pass at their unchanged deadlines; this is not proof of a production UI fix. Earlier hosted jobs are not restarted; fresh matching-head and installed/physical gates remain required.

Four existing packaging prerequisite/unknown-native contracts, type/build/version, whitespace and public-source checks also pass.

Full accepted P0/P1 remains binding, including complete provenance/history/performance; embedded/live routing/resources; live Hindsight; authoritative integration receipts; actual Resonant Voice/audio; wiki/search and existing MCP services; plans/jobs/delegation; Home/mobile/multiple windows; and full platform/package/installed/update/rollback/privacy acceptance. Keep DSH, private/old work, selected releases and approved model/speech/GPU placement. This source checkpoint does not qualify merge, release selection, DSH retirement or full-goal completion.

## Desktop specialists in durable jobs — October 11

Implementation **`f3a3d4ac476f71c86ea0f2c9ffe3fcfb218cbb91`** consolidates the [desktop specialist](DESKTOP-SPECIALIST.md#shared-durable-jobs-lifecycle--october-11) with [durable Pi jobs](PI-JOBS.md#desktop-specialist-jobs). Awaited `desktop_delegate` and background operator/model starts use the same public SDK producer, frozen selected image model/effective thinking level, fixed tools and strict brief. The child has distinct saved native history, screenshots, tool pairs and provider observations. OS consent, evidence and independent Stop retain parent ownership. Both evidence intent and the job checkpoint precede input dispatch. Restricted approvals appear on the parent with child scope. Parent/job/child/direct desktop Stop reach the actual worker; unconfirmed release stays unknown even after cancellation. Restart never reconnects or replays. Known usage is attributed once through the existing confirmed native marker. Ordinary parent settlement now preserves a background child’s approval and consented desktop connection; direct desktop tools are fenced from admitted desktop jobs as well as running specialists.

The actual standalone Harness Jobs form accepts task/success criteria/constraints and bounded execution. Parent-owned child-native pages/hash-bound excerpts and optional provider observations/payload excerpts also work in the scoped cold read-only inspector. These reads do not infer, dispatch producers or add usage. The existing Native/Browser layout and explicit model/speech/GPU settings are preserved. Standalone direct specialist runs also save private native history; new child files are tightened to 0600 after public message events and settlement inside 0700 directories. Native history and optional provider captures have separate retention from the desktop evidence quota; no global storage or spending bound is claimed.

Final full-source Node: **820 cases/818 passes/two existing optional skips**, zero failures/cancellations. Final ordinary unselected stage **20**, bundled Node **24.19.0**: **212 passes across 47 files**, zero failures/skips, with **four test workers** and unchanged product/test deadlines. Actual Host/public SDK/desktop Python-client IPC exercises synthetic consent, fresh tokens, saved intent, success/refusal/disconnected input/failed Stop, request/tool/output/time bounds, scoped approvals, foreground/background settlement, direct/parent/individual Stop, crash recovery, cold originals and one-time usage. Actual Chromium qualifies the desktop form, literal HTML rendering, 640-pixel viewport, child original/payload inspection, Stop and scoped cold reads. The separate current public ESM SDK-root fixture passes 24 source and 14 staged specialist cases; the focused five staged MCP authorization cases pass. The independent desktop wire peer is not physical OS consent or live model perception. Native Python application/service source is unchanged from retained 872-case/835-pass/37-skip evidence; no new full Python run is claimed.

All **336 compiled files** match stage 20. All **19,088 production dependency files**, **709 license-inventory files**, Node/lock/distribution/native records match preceding stage 19. Strict Debian native inventory remains **126 npm instances/four native components**. Selected DSH ring source equals preceding published HEAD, and its compiled/staged bytes plus original MIT/source notices match the preceding qualified stage. No new dependency, native binary, supplier-private source, SDK patch/private entry or copied upstream module is introduced. Root authored-source licensing and existing selected MIT notices remain distinct. Build/type/shader/design/version, authored whitespace and tracked/history private-source boundary checks pass. All final build/test/staging handles settle. Two remaining exact-alias offscreen brokers are authenticated-shut down after private state/key/socket and process listening-inode verification; all alias processes are gone before removing only its owned directory link/empty directory. Earlier matching brokers had already exited.

Retained preparation/failure evidence: the synthetic model first assumed screenshot results ended with a plain tool message and used the wrong wire output-limit field; current assertions follow actual multimodal SDK messages and published provider fields. The native-file permission assertion found the SDK’s ambient 0664 mode; current specialist protection enforces 0600. A full crash assertion sampled native bytes before the dispatched action’s result had saved: **820 source cases/817 passes/one failure/two skips**. It now waits for the next actual provider request after that tool result, without changing product behavior or deadlines. A temporary staged SDK-root driver used CommonJS resolution for the import-only public package; it failed before specialist tests (**807 source cases/804 passes/one failure/two skips**, **199 staged cases/198 passes/one failure**). It now selects the package’s published ESM root and the staged compiled specialist. The default-parallel staged cohort then had **212 cases/211 passes/one failure**: existing MCP metadata sign-in evidence reached its 1000-ms request timeout during simultaneous full-source/staged work. The same five-case MCP file passed focused and the final 47-file stage passed with four test workers and unchanged timeouts. Contention is an inference; a sole production/root cause or product fix is not claimed. Final counts above supersede these scoped runs.

Preceding published **`7069d383e035ee322132634a70df2338d4a7be1a`** has **20 hosted successes and two verified running Windows native-runtime jobs** at observation: [x64 114407594082](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38117688497/job/114407594082), [ARM64 114407594116](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38117688497/job/114407594116). No hosted job is manually restarted or cancelled. Fresh matching-head hosted/package/platform acceptance remains required. The Mac synthetic fixture uses its own presence-only helper stub and private desktop peer; physical Mac Screen Recording/Accessibility/capture/input and installed acceptance remain separate. Windows desktop control is unavailable, and desktop-wire cases are explicitly skipped there.

This closes the specialist’s separate ephemeral lifecycle gap within the recorded source/staged scope. It does **not** close the combined P1 or full accepted migration. Actual concurrent Browser/MCP/desktop/live-provider workflows; Windows descendant-tree Stop; structured/live MCP health/OAuth/search/Playwright/Comfy/Blender/Unreal; complete provenance/global/legacy/attachment history and representative performance; embedded/live routing/resources/Hindsight and authoritative integration receipts; actual Resonant Voice/audio and wiki/search; Home/mobile/multiple windows; complete SDK/resource/effect failure boundaries; and all platform/package/physical installed/update/rollback/privacy gates remain required. Preserve canonical dirty main, historical/private work, selected releases, DSH and explicit model/speech/GPU placement. This checkpoint authorizes no merge, installed promotion or DSH retirement. The complete Harness goal remains active.


## Original live Trajectory binding — October 11

[The copied GUI guide](DSH-GUI-ON-PI.md#original-live-trajectory--october-11-follow-up) records main-session live text/reasoning request linkage and root SDK tool-start projection into the original renderer. Source qualification is 135/135 across seventeen files, with exact identity, Stop/unknown outcome and no-replay checks; ordinary bundled-Node qualification also passes 135/135 and installed acceptance is separately identified. Supplier layout/CSS/licenses and model/speech placement remain unchanged. Full P0/P1, migration, service/privacy/package/physical-platform gates and DSH retention remain binding; this increment does not complete the goal.


[Installed original live Trajectory qualification](DSH-GUI-ON-PI.md#installed-live-trajectory-qualification--october-11) records corrected implementation 39b92629ba51bccdeb81018960ef3ee4bd11427e in private MX release 20261011-161859-071bde6e, paired 135-case source/ordinary cohorts, original local Qwen live output/completed timing, preserved ten histories and zero replay. Both native/Host roots match and full inventory passes; production/model/speech placement remains unchanged. This does not close full P0/P1, migration, live-service, privacy/package/physical-platform gates or authorize DSH retirement.

## Live prompt improvement and ambiguity — October 14

A real local-Qwen test of the original Harness Improve control exposed a semantic
failure that deterministic fixtures do not measure. The authored fragment
`mention AX-417 end Next review: Friday` was rewritten as an assertion that the
item had ended. The model returned valid rewrite JSON, but added a fact absent
from the draft. The rendered result and Undo worked; this result is retained as
a failed meaning-preservation case, not a successful prompt improvement.

The Pi inline-editor override now explicitly takes precedence over earlier saved
editing advice to choose an interpretation or ask questions. It limits editing
to wording/grammar/organization, preserves factual claims, negation, uncertainty,
quantities, identifiers, dates, conditions and output constraints, and distinguishes
mentioning an item or output placement from asserting a state about that item.
A first live guidance-only retest removed the explicit ended-state claim, but a
Native rewrite still assigned the identifier an unintended output position. That
result remains an incomplete meaning-preservation outcome. The model now has an
explicit `{"kind":"unchanged"}` response for ambiguous/uncertain or already clear
input. The runtime accepts only that one-key shape and returns the exact original
draft, including whitespace, through the existing rewrite reply with an optional
`unchanged` flag. A model-provided replacement on that shape is refused. The model
continues to have one request; no automatic second attempt or semantic judging
loop is added.
This is model guidance, not an automatic semantic verifier or a guarantee that
arbitrary rewrites preserve meaning. Existing editable draft/Undo remains required.
The one-request, tool-free transaction, structured response validation, privacy,
receipts, cancellation and conversation ownership are unchanged. Native, Browser
and original Harness Pi controls use this same runtime policy; no layout, supplier
source, dependency or production model/voice setting changes.

The initial private driver also looked for the wrong metadata filename. It resumed
its saved seed conversation without repeating the exchange. A later native-byte
assertion used a baseline from before cold GUI loading: the sole appended
`session_info` title predates the improvement receipt, while prior bytes and
conversation content remain unchanged. Both preparation failures remain retained.
Qualification source **c543b75e1cbed744b4c94030e3d61a0dc2d5d43c**, product **0.2.13**/Pi **1.1.0**,
passes strict check/build and focused source/fresh ordinary **5/5 each across four
files**, two workers, unchanged deadlines, no skips. The actual SDK/HTTP tests
accept a one-key unchanged response without trimming Unicode/whitespace, reject
an unchanged response carrying replacement text, and retain no-replay, cancellation,
revision, tool refusal, Native and loaded Browser contracts. All **908 compiled
files** match; the isolated base's complete dependency/Node bytes and 155 production
npm instances remain unchanged. These are Linux tests, not installed Mac/Windows
or physical acceptance.

A fresh real local-Qwen profile passes functional transaction checks through the
original Harness, production Qt window and loaded Chromium extension. Three
completed draft transactions each make one request. Undo restores each original;
parent display history, native bytes and observations remain exact. A fourth
transaction is canceled through Browser Escape after actual upstream Qwen output
arrives: its draft remains intact, connection closes and no retry occurs. Including
one authored seed exchange, **five provider requests** are observed. Draft calls
have no tools, one user input and no parent chat, workspace sentinel/path or memory
context. Application improvement receipts retain metadata, not draft/result bodies.
The original UI, native and 640×900 Browser screenshots are inspected. Owned Host,
Browser, Native and prompt processes settle; a separately auto-started private
memory service is identified by exact test HOME/command and stopped gracefully.
No owned process remains; owner review processes and installed selection survive.

Functional success does not establish semantic acceptance: Harness returns the
ambiguous draft exactly; Native preserves the requested identifier and final line;
Browser still attaches the identifier/ending wording unclearly. All three retain
Undo. The earlier added-state and first Native placement errors remain failures,
and arbitrary rewrite quality is unqualified. There is no automatic semantic
verification or automatic submission of an improved draft.

A preceding run reaches the unchanged **60-second** request limit with reasoning
output and no answer; the original draft survives and the receipt is canceled.
The inherited local model definition has `reasoning:false`. Pi therefore sends no
thinking control, despite the draft session requesting thinking off. Adding public
`compat.thinkingFormat: qwen-chat-template` in the disposable profile also sends no
control while that capability remains false. The later passing run does **not**
prove that attempted mapping changed behavior or resolved latency. No owner model
metadata, context/concurrency/precision, service or GPU placement is changed.
Correct explicit provider capability/mapping and representative timing/semantic
acceptance remain open; no deadline is increased or unknown request replayed.

The current owner review still runs **9f5bc70**, with its full **24,288-entry**
inventory verified afterward; these newer source changes have not replaced it.
The preceding cfe5fab [Validate 38568478466](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/38568478466)
passes SDK/core, native interaction/recovery/first-run, production inventory and
extension notices before refusing the retained Office exact-source/engine-rebuild
packaging gate. New-head hosted and all broader migration/release gates remain.

## Passive Pi speech bridge foundation — October 15

[Pi voice bridge foundation](PI-VOICE.md#passive-bridge-foundation--october-15-2026)
at **ecab71a4** reuses the public scoped transport and passively observes live
Pi SDK assistant text. The 19 focused cases pass, including actual Pi 1.1.0
and existing Codex Native/Browser paths with synthetic speech. Pi Host/surface
wiring, truthful voice memory mode, a separately qualified companion and actual
ASR/TTS remain required. The GUI, current MX review and installed/services stay
unchanged. [Portable evidence](../release/harness-pi-voice-foundation-qualification.json).

## Pi Host speech ownership — October 15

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

## Linux registration and portable web builds

Registration and startup installation create private parent directories even
under a group-writable login umask. Existing directory permissions are left
intact. An unsafe existing profile continues to require review.

The browser build uses project-relative raw and Metafolder identifiers. The
spreadsheet patches remain in an isolated temporary directory. The bundler
reads patched bytes at the installed module identities to preserve nested
dependency selection, attribution and reproducible chunk names.
