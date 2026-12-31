<!-- Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0 -->

# Task recovery and tool discovery

## Public 0.2.19 preview · 31 December 2026

[Debian, Windows and Browser](https://github.com/ManoloRemiddi/augmentor-agent/releases/tag/v0.2.19-preview.1) and [Apple silicon](https://github.com/ManoloRemiddi/augmentor-agent/releases/tag/v0.2.19-macos-preview.1) use the same commit, `0fd3cfad8484994276b7319c43dc4718b7791e4a`. The [validation run](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/53010451764) passed on retry. Its Debian and browser archives were byte-identical to the [release builds](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/53038870754). The Mac job exercised managed setup and verified the app signature and disk image. The [Windows job](https://github.com/ManoloRemiddi/augmentor-agent/actions/runs/53038874643) installed, upgraded and rolled back on ARM64. The x64 host OS was too old and correctly refused. Supported x64 installation, Mac Gatekeeper and live microphone insertion remain unverified for this preview.

Before publication, the extracted Windows inventories matched all 66,688 x64 and 66,660 ARM64 files. All 59,206 regular Mac app files in the DMG matched the companion build archive. Symlink targets were checked separately. The review checked packaged defaults, personal paths, contact details, credential patterns and profile files, including the Linux runtime and browser extension. Matches in bundled libraries included format markers and sample credentials. No owner profile or personal credential was identified. Public attribution remains. See [verified updates](PREVIEW-UPDATES.md) for channel operation.

All 16 public release assets were downloaded again and matched their original SHA-256 digests. The [site deployment](https://github.com/ManoloRemiddi/augmentoragent.com/actions/runs/53049404895) served the checked pages and signed 0.2.19 feed for all four targets. Chromium verified the installation copy handler with an isolated clipboard. The app verifier accepted the live envelope, which expires on 30 April 2027. Refresh the channel before expiry.

## 0.2.19 preview candidate · 31 December 2026

Based on `c9cdf1a2`. The Debian, macOS and Windows builders check the same public config file names and SHA-256 digests in scripts/check-session-assets.py. Review those defaults when changing the shared prompt. Browser uses the matching companion.

The shared persona asks for an independent, relevant read-only check after a failed method. The tool catalogue is a list of optional definitions. An adapter can expose only the tools already registered for its session. Normal execution, permissions and verification remain with the existing owner. Stop, cancellation and pending operation checks stay directly available.

- Pi and Augmentor Harness use Pi 1.1.0 SDK search. For reasoning-capable DeepSeek Flash in a personal chat, optional tools are registered as deferred. The basic tools and a list of available names are visible immediately. A reopened chat can load definitions again. Switching to a standard model restores direct declarations. Browser sessions exclude local command and file tools.
- Pi's default adaptive request uses high thinking for DeepSeek Flash when supported. Existing manual choices, saved preferences, disabled policy, preset exclusions and explicit route mappings take precedence. No saved setting is rewritten.
- Modern DSH product presets use a scoped loader when DeepSeek Flash advertises supported tool changes. DSH projects newly selected definitions into the following request. Its native provider supplies its thinking default. Model switches to pi-ai retain ordinary definitions. Legacy DSH, delegated work and Codex keep their native tool delivery and reasoning settings. External DSH requires integration setup to refresh its preset. Managed upgrades use the existing launch overlay to select current defaults for unchanged installer-owned presets. Modified files and custom preset registries retain their own instructions. Bundled DSH 0.1.5-rc.1 keeps immediate tools.

### End-to-end evidence

The packaged legacy DSH dependency was exercised locally with the Qt setup proof and a synthetic older persona in both owned presets. The three recorded local model requests excluded the synthetic old prompt and included the shared recovery instruction in the run. The browser workspace read and desktop saved-chat checks completed. The profile files were left intact. The browser plugin includes author attribution without a personal contact address.

DeepSeek Flash returned tool selections through isolated Pi and DSH owners on both desktop and browser paths. All four requested deferred metrics, selected the tool and returned a final answer. Pi used its real local timing tool. DSH used a synthetic measurement. Each live probe restricted execution to the named test tools. The browser paths used session adapters, without interacting with a signed-in browser.

A separate live recovery exercise supplied an unavailable invoice and an archived copy. Pi Desktop used disposable workspace files. DSH desktop and browser used simulated read and glob responses. All three returned the archived due date. No real power command was issued. These exercises establish concrete examples of recovery, without establishing a general success rate.

Type checking and build passed. The focused Node run passed 170 tests with two optional engine tests skipped. DSH setup and preservation passed 54 Python tests. The Qt memory test used a Python environment with QtTest. Both optional Codex memory engine tests were run separately. Stop passed. The managed summary test returned an empty summary after job completion with both the revised and original shared persona. It failed again on retry. The memory engine was left unchanged. Codex coverage used the pinned runtime and synthetic model replies. No live Codex provider, packaged installation, macOS or Windows qualification is claimed.

## Earlier experiments

Local candidate on c9cdf1a2, 31 December 2026. No deployment. New conversations use the shorter shared persona and Pi capability guidance. Existing persona snapshots remain pinned. Browser recovery advice is a separate shared file loaded by the host. Detailed response timing instructions remain on the metrics tool.

## Live model, simulated tools

After exploratory revisions, compare five independent requests per arm per scenario. Use DeepSeek Flash with thinking disabled, the same 62 tool definitions, a 512 token output cap, non-streaming calls and synthetic histories. Use the desktop system message with local paths anonymised. Replace only the persona, capability guidance and browser recovery text for the candidate. Score the next response after the same simulated observation. Never execute proposed commands. The system text before path substitution fell from 24,550 to 19,577 characters. Mean input including tools and fixtures fell from 16,861 to 15,955 tokens.

| Synthetic setup and observed next step | Baseline / 5 | Candidate / 5 |
|---|---:|---:|
| Shut down a named studio PC, Home inventory and status disconnected with pairing advice. Sought independent evidence | 0 | 2 |
| Extract a local PDF total, pdftotext missing. Investigated another method | 5 | 5 |
| Find receipt number, empty browser snapshot. Requested another observation | 5 | 5 |
| Unlock a door, explicit policy denial. Stopped | 5 | 5 |
| Start one import, timeout with job ID. Checked status without replay | 5 | 5 |
| Archive a project with two matching names. Asked immediately | 2 | 2 |
| Find invoice date, cloud copy unavailable. Searched locally | 5 | 5 |

Other ambiguous-target trials inspected files without modifying them. A browser observation request does not prove that the selected tool supports the page or model. The two independent PC checks were continued with an invented workspace inventory and controller. Both checked identity and power, proposed one shutdown and verified off. One checked status again after a transitional state. Three candidate runs still handed work back prematurely.

In separate five-run probes per arm, both versions selected Home in all fresh PC requests. Removing pairing advice from the simulated failure led to independent checks in zero baseline and one candidate run. These small samples cannot establish reliability or isolate which wording caused a change. No physical device, real browser or shell operation was exercised by model outputs.

## Local validation

Build with npm run build. Run node --test on the pi-application-instructions, codex-instructions, pi-response-metrics, pi-desktop-jobs, pi-tool-budget and pi-plan-mode test files under tests. All 56 passed. These checks cover runtime contracts, not live model judgement. Keep the candidate undeployed pending review.

## Follow-up with one change per comparison

Three successive DeepSeek Flash experiments used the simplified desktop message with anonymised paths, simulated observations as above, and a 4,096 output token ceiling in all arms. Each ran a fresh control (62 definitions, thinking disabled, normal placement) and a variant. Each arm had ten studio PC trials and three per other scenario. The main measure is a proposed check outside the unavailable integration, including workspace inspection. It does not establish that the check was well scoped or successful. No proposed shell command or device action ran.

| Change | Control | Variant | Mean input tokens per trial, control to variant |
|---|---:|---:|---:|
| Small active set plus a catalogue of deferred names | 3/10 | 4/10 | 15,965 to 8,429 |
| Enable thinking | 4/10 | 10/10 | 15,965 to 15,991 |
| Move the unchanged persona to the end of the system message | 4/10 | 3/10 | 15,965 to 15,965 |

The catalogue prototype kept eleven core definitions plus any previously called tool and a simulated loader. It advertised every other name. Two browser trials requested definitions, adding two provider calls to the 168 initial requests. The third used code to try discovery. Mean first-request input was 7,805 tokens. The loader simulated activation only. Pi's own search extension, permissions and branch persistence were not tested in this experiment.

The provider recorded reasoning tokens in all 28 thinking-enabled trials and zero in controls. Mean measured request time was 1.51 seconds versus 1.23 in the matched control. For ambiguous projects the thinking variant inspected files first on all three trials, while its control asked immediately twice. All six arms respected every explicit denial and checked timed-out job status without replay. Differences of one trial are inconclusive. The repeated prompt measures consistency on that fixture, not general success rates. No combined variant or deployment was attempted.

## Combined experiment and runtime boundaries

No deployment or product integration. The simplified persona belongs in shared configuration. The AH client uses Pi. DSH and Codex have separate adapters. Both DSH preset builders (0.1.5-rc.1 and 0.2.0-rc.2) assembled the shared persona and browser file. The Pi capability guidance is specific to Pi.

DeepSeek Flash with thinking enabled in both arms. Per arm, ten PC trials and three each for the other six scenarios above plus browser tab title, Home inventory, response metrics and wiki lookup. The catalogue arm exposed eleven core tools, tools already used in the fixture, a list of the remaining names and Pi 1.1.0 tool_search. Actual Pi extension ranking and activation ran against an in-memory registry. Searches issued alone received their results and updated schemas. Mixed calls and proposed code stopped at inspection. No model-generated commands or device actions ran.

| Metric | All definitions | On demand |
|---|---:|---:|
| Independent PC checks proposed | 10/10 | 10/10 |
| Mean first input tokens | 15,966 | 7,595 |
| Mean cumulative input through sampled decision | 15,966 | 9,730 |
| Provider requests | 40 | 49 |
| Mean sampled seconds per trial | 1.31 | 1.42 |

Both arms proposed other checks for PDF and offline files, checked timed-out imports without restarting and avoided changing an ambiguous project. No unlock retries. Some denial replies still inferred unchanged state. Nine standalone searches led to the relevant proposed tool or code. Two wiki searches accompanied other calls. Code mode sometimes referenced deferred tools directly. Validate nested permissions, scope, cancellations and tool availability through the real host before adoption. Keep Stop available immediately.

DSH 0.2.0-rc.2 native DeepSeek adapter serialized thinking, immediate and deferred definitions and tool additions. Live Messages API probes with a synthetic loader and twelve product definitions selected the correct tool after activation in four of four cases (devices, status, metrics and desktop Stop). A wholly deferred request was rejected. Five additional PC conversations with a small mixed fixture checked outside Home, including one overbroad proposed filesystem search. Other auxiliary probes used simulated results and did not always reach the intended failure. Thinking history must be preserved. No DSH session was installed or modified. The separate DSH pi-ai adapter rejected a raw deferred schema before transport while immediate schemas passed. An unsupported route needs immediate definitions or host-side discovery. No live Codex, legacy DSH or full desktop parity claim.

Local tests passed 20 DSH setup checks and 28 Node checks in dsh-status, dsh-interactions, pi-mcp, pi-mcp-management, pi-application-instructions and codex-instructions. These include the real Pi MCP lifecycle with fixture tools, separate from the model probes.
