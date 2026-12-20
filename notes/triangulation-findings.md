# Triangulation findings — Claude surfaces docs

## CLUSTER 4 — Taxonomy & other places (agent ad466, DONE)

Verdicts:
1. Claude Code = CLI + desktop + web(claude.ai/code) + VS Code & JetBrains — CONFIRMED but INCOMPLETE: docs list 6 incl. **Mobile**; VS Code covers forks (Cursor, Windsurf).
2. "Claude Code on the web" — CONFIRMED but RENAMED to **"cloud sessions"** ("previously known as Claude Code on the web"). Isolated VM, repo cloned, GitHub via proxy. GA **Sept 23 2026**, Pro/Max/Team.
3. Claude in Slack / "Claude Tag" — CONFIRMED; "Claude Tag" replaced older "Claude app in Slack" (~Aug 3 2026). Team/Enterprise. Now GA.
4. Claude for Microsoft 365 — CONFIRMED (umbrella). Excel/PPT/Word GA; **Outlook GA Dec 16 2026**, all paid plans, Mac+Win, M365 sub.
5. Claude Meetings — CONFIRMED. ~Nov 12 2026, beta, **Google Meet only**, labeled participant. Team on-by-default; Enterprise owner enables.
6. Shared "cloud floor" on web/desktop/mobile AND Chrome — **STALE/partly WRONG**: floor runs on web/desktop/mobile; **Claude in Chrome is a separate extension surface, not a place the floor "runs."** Qualify Chrome. [NOTE: treat as soft flag — Chrome side-panel does surface a Claude chat; parity on Projects/artifacts is the uncertain part.]
7. API/Console — CONFIRMED; now "Claude Developer Platform," console.anthropic.com.

Missing surfaces: Cowork (folded into Claude, was Jan–Jul 2026), Claude Docs/Slides/Design (beta ~Sept 16 2026), Office add-ins distinct from Outlook, Claude Code ancillary (Projects, Remote Control, Channels, scheduled tasks, self-hosted envs), 3P model access (Bedrock, Vertex, Foundry).

Key sources: code.claude.com/docs/en/platforms, /claude-code-on-the-web; anthropic.com/news/claude-code-on-the-web; claude.com/docs/claude-tag; claude.com/changelog/claude-for-excel-powerpoint-word-generally-available; claude.com/product/cowork; claude.com/changelog/claude-in-chrome-generally-available.

Gating: Tag & Meetings → Team/Ent. Cloud sessions → Pro/Max/Team. Office/Outlook → all paid. Chrome → paid, Chrome only. Docs/Slides → Pro/Max beta.

## CLUSTER 2 — Desktop (agent a7372, DONE)

1. Mac+Windows — CONFIRMED but INCOMPLETE: **Linux app (beta)** exists (Ubuntu/Debian, x64+arm64). "Mac and Windows" understates.
2. Only consumer surface reaching local machine (files r/w/delete, run code) — CONFIRMED. Deletes prompt by default.
3. Local MCP + .mcpb bundles vs cloud connectors — CONFIRMED. .mcpb = zip of local stdio MCP server + manifest, 1-click install.
4. Computer use = beta, gated Team/Enterprise — **WRONG / BACKWARDS**: **GA on Pro/Max/Ultra** (toggle, sometimes on by default); **beta only for Team/Enterprise** (off until Owner enables). The matrix "Beta" cell + §04 "Desktop, beta, Team/Ent" + §05 "(Team/Enterprise beta)" are all inverted. [BIGGEST ERROR]
5. Install Artifact as native app (Mac/Win) — CONFIRMED. Beta, announced Nov 24 2026, all plans (Team on by default; Ent off until Owner). Not mobile/web/Linux.
6. Built-in browser isolated, no logins unless imported; Desktop+Cowork — CONFIRMED, with nuance: logins **persist across sessions** once signed in; isolated *from your own browser*, not login-free over time. Cookie import Chrome/Edge/Brave/Chromium/Firefox (not Safari).
7. Sharing only web/desktop; install-as-app desktop only — CONFIRMED.

Notes: "Code" tab = Claude Code, SAME product (GUI inside desktop app, shares config; `dontAsk` is CLI-only). Cowork is MERGING into unified "Claude" (Chat+Cowork one convo); default-on most orgs **Feb 1 2027**; docs label old split "Legacy" — any "Cowork is a permanent distinct mode" claim is going STALE.
Sources: claude.com/download (Linux); support.claude.com/en/articles/14128542 + changelog/computer-use-beta-team-enterprise (Nov 20 2026); claude.com/blog/install-as-app (Nov 24 2026); support 17153992 (artifacts); claude.com/docs/connectors/building/mcpb.

## CLUSTER 1 — Chrome (agent a8da, DONE)

1. Works in Chrome AND Edge, not mobile — **WRONG on Edge**: Anthropic explicitly excludes Edge + all other Chromium browsers — **desktop Google Chrome ONLY**. "Not mobile" CONFIRMED. → Fix matrix "Chrome/Edge logins", §04 "Chrome / Edge", §08 "Chrome/Edge".
2. Acts as signed-in you (click/type/fill, your logins) — CONFIRMED. Can also request creds via 1Password/secure form.
3. Paid plans only; began 2025 research preview (1,000 Max) — CONFIRMED. Now GA on every paid plan.
4. Enterprise OFF by default; admin allow/blocklists — **STALE on default**: Team=on by default; **Enterprise=ON by default** (flipped ~Sept 10 2026); **HIPAA orgs stay OFF**. Allow/blocklist CONFIRMED. → §06 trap "Enterprise ships Chrome off by default" is now STALE (HIPAA is the exception).
5. Distinct from built-in browser + computer use — CONFIRMED.

Timeline: research preview Aug 25-26 2025 (1,000 Max) → all Max Nov 24 2025 → Pro/Team/Ent Dec 18 2025 → GA every paid plan Aug 26 2026. Safety: unmitigated injection 23.6%→11.2% mitigated at launch; GA adds probes+classifier; "moving target."
Sources: support 12012173 (platform/plans), claude.com/blog/claude-in-chrome-generally-available, support 13065128 (admin defaults/HIPAA), anthropic.com/news/claude-for-chrome.

## CLUSTER 3 — Mobile (agent a0df, DONE)

1. Camera/location/mic inputs — CONFIRMED w/ caveats: mic solid; **location gated OFF for Team/Enterprise**; camera under-documented; docs iOS-centric. Don't state unconditionally.
2. Apple Health / Health Connect, read, beta — CONFIRMED: read-only, beta, **Pro/Max/Ultra, US-only**. Shipped ~Jan 11 2026 (press "now available" ~Jan 22 — date conflict; original post didn't list Ultra).
3. Widgets, Shortcuts, Apple Watch — CONFIRMED. Watch app launched **Dec 1 2026**, voice-first, all plans. **No Wear OS** equivalent. Custom widgets beta/Pro+/iOS 26.4+.
4. Personal Finance US-only/Pro+ — CONFIRMED: beta, US-only, Pro/Max/Ultra, read-only via Plaid, Nov 5 2026. **NOT mobile-only** (web/desktop too).
5. "Thinner than web only on artifact sharing + connector setup" — PARTLY: connector setup limit real (beta; custom unsupported on mobile); the **"only on those two" is overstated/unverifiable** — soften.

Copy fix: "Pro+" for health → "Pro/Max/Ultra, US only."
Sources: support 11869619 (iOS/Health), anthropic.com/news/healthcare-life-sciences (Jan 11 2026), support 10263469 (widgets/Shortcuts), support 11176164 (connectors), 9to5mac Personal Finance (Nov 5 2026).

## GEMINI framing check (DONE)
Confirms the sharp structural point: calling Desktop the ONLY machine-reaching surface is loose given Claude Code CLI also runs locally (capstone hedges this; index/desktop standalone state it flatly). Other Gemini points (persistence, autonomy thresholds, trust models) are enrichments, not errors — docs already cover blast-radius (§04) + managed deployments.
