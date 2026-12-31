// Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import {createToolSearchExtension, type ExtensionAPI, type ExtensionFactory} from '@earendil-works/pi-coding-agent';
import {onDemand} from '../../contracts/src/tool-catalogue.js';

// Wrap only first-party registrations. Never change grants or MCP exposure.
export function productTools(enabled: boolean) {
  return (factory: ExtensionFactory): ExtensionFactory => !enabled ? factory : pi => factory({
    ...pi,
    registerTool(tool) {
      pi.registerTool(onDemand(tool.name) && !tool.exposure && tool.defaultActive !== false
        ? {...tool, exposure: 'deferred'} : tool);
    }
  });
}

export function discoveryPrompt(pi: ExtensionAPI) {
  // A model switch keeps the same SDK owner. Restore ordinary declarations on
  // other routes and remember which product tools were loaded before switching.
  let fallback: Set<string> | undefined;
  pi.on('before_agent_start', (event, ctx) => {
    const active = new Set(pi.getActiveTools());
    const tools = pi.getAllTools();
    const optional = tools.filter(t => t.exposure === 'deferred' && onDemand(t.name));
    if (ctx.model?.id !== 'deepseek-flash' || !ctx.model.reasoning ||
        !tools.some(t => t.name === 'tool_search')) {
      fallback ??= new Set();
      for (const {name} of optional) {
        if (!active.has(name)) fallback.add(name);
        active.add(name);
      }
      // A managed MCP server may independently require SDK search.
      if (!tools.some(t => t.name.startsWith('mcp__') && t.exposure === 'deferred'))
        active.delete('tool_search');
      pi.setActiveTools([...active]);
      return;
    }
    if (fallback || !active.has('tool_search')) {
      for (const name of fallback ?? []) active.delete(name);
      fallback = undefined;
      active.add('tool_search');
      pi.setActiveTools([...active]);
    }
    const names = optional.filter(t => !active.has(t.name)).map(t => t.name);
    if (names.length) return {systemPrompt: event.systemPrompt + '\n\nAvailable on demand via tool_search: ' + names.join(', ')};
  });
}

// Native sessions already register SDK search through ManagedMcp.
export const browserSearch = createToolSearchExtension();
