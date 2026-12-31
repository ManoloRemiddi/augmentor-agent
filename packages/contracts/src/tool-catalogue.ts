// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0

// Presentation only. Unrecognised tools, cancellation, status and result checks
// stay immediate. Each adapter intersects this list with its own registrations.
const optional = new Set([
  'home_devices', 'home_set', 'home_read', 'home_request',
  'response_metrics', 'web_search', 'web_fetch',
  'wiki_query', 'wiki_write', 'wiki_rename', 'wiki_scaffold', 'wiki_archive', 'wiki_lint',
  'linux_desktop_connect', 'linux_desktop_snapshot', 'linux_desktop_action',
  'linux_browser_open', 'desktop_delegate', 'desktop_evidence',
  'browser_screenshot', 'browser_navigate', 'browser_click', 'browser_type',
  'browser_observe', 'browser_press_key', 'browser_insert_text', 'browser_pointer',
  'browser_document_read', 'job_start', 'job_read', 'job_wait'
]);
export function onDemand(name: string) { return optional.has(name); }
