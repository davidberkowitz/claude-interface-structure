# claude-interface-structure

A field guide to the **Claude interface ecosystem** — the surfaces through which people use Claude (Web, Desktop, Mobile, Claude in Chrome) and the shared cloud floor beneath them — plus the design-system and fact-checking audits behind the guide.

Everything here is current to **20 December 2026**, with a stated shelf life of about a month (the underlying product moves fast). A re-verify checkpoint is noted at the end.

By **David Berkowitz** · research from **Anthropic Claude** · images from **Google Gemini Nano Banana**.

---

## What's here

### `docs/` — the artifacts (self-contained HTML, open in any browser)

The guide, organized around one idea: the surfaces don't sit on a single "better/worse" line — they sit on **two axes of reach** beyond the cloud (into your *machine*, raised only by Desktop; into your *logged-in browser*, raised only by Claude in Chrome), with Mobile adding the phone's senses.

| File | What it is |
|------|------------|
| `claude-surfaces-index.html` | Field-guide landing page — the map + links to every teardown |
| `claude-surfaces-merged.html` | **The capstone:** "Five Claudes, One Map" — two axes, master matrix, decision guide |
| `claude-web-vs-desktop.html` | Quick three-tier comparison (Web / Desktop / Mobile) |
| `claude-interface-anatomy.html` | Web surface, in depth |
| `claude-desktop-anatomy.html` | Desktop app, in depth (the machine-side Claude) |
| `claude-mobile-anatomy.html` | Mobile app, in depth (cloud + the phone's senses) |
| `claude-in-chrome-anatomy.html` | Claude in Chrome, in depth (acting as the signed-in you) |
| `claude-surfaces-palette-audit.html` | **Audit 1:** CIEDE2000 separation + colorblind simulation + WCAG contrast of the color system |
| `claude-surfaces-claims-audit.html` | **Audit 2:** independent triangulation of every product claim against live Anthropic docs + independent sources + Gemini |

Hero images (`*-hero.png`) and the colorblind-simulation chart (`palette-cvd-sim.png`) live alongside the HTML so each page renders with its illustrations.

### `scripts/`
- `palette_audit.py` — hex→Lab, CIEDE2000, WCAG contrast, Machado-2009 colorblind simulation; renders the swatch chart.
- `gen_heroes.py` — resumable parallel hero generation via Nano Banana Pro. *(Expects a Gemini API key at `/tmp/k.txt`; none is stored in this repo.)*

### `notes/`
- `triangulation-findings.md` — per-claim verdicts (CONFIRMED / STALE / WRONG / UNVERIFIABLE) with sources, from the four parallel research agents + Gemini.

### `learning/`
- `Claude-Surfaces-ColorSystem_Learning_v1.md` — the "explain it over coffee" debrief: how the color system was built and unified (Part 1), then measured and the claims fact-checked (Part 2).

---

## The audits, in one line each

- **Color:** five hues clear ΔE 15 in normal vision and all pass WCAG — but desktop-blue and mobile-violet collapse under red–green colorblindness (~8% of men). The laptop/phone **icons** are what keep them apart, which is why color is never the only cue.
- **Claims:** the two-axis *structure* is independently confirmed; the fine print had 2 flat errors, 4 stale items, and several overstatements — all corrected across the docs. **Framework ages slowly; facts age fast.**

## Re-verify

Facts are current to 20 Dec 2026, ~1-month half-life. Re-check around **20 Jan 2027**: computer-use plan-gating, Claude-in-Chrome platform/defaults, the Cowork→unified-Claude merger, "cloud sessions" naming, and Apple Health / Personal Finance gating.
