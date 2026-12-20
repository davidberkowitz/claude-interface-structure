# Learning — unifying a seven-document color system (and re-rolling six heroes)

David Berkowitz · research from Anthropic Claude · images from Google Gemini Nano Banana · 20 December 2026 · v1

Pour a coffee. This one is about a deceptively small request — "reserve orange for cloud, pick four other hues, name the icons" — that turned into retrofitting a color system across seven already-published documents and regenerating every hero image to match. The interesting part isn't the colors. It's what "keep it consistent" actually means when the thing you're being consistent *about* lives in seven separate files that each render on their own island.

## Step 1 — The approach, and why

The starting point was a diagnosis, not a palette. The old set used three warm hues — terracotta, saffron, olive — plus a teal. Four colors, three of them neighbors on the wheel. That's why it read "muddy": your eye can't cleanly separate terracotta from saffron from olive at a glance, especially at thumbnail size. So the fix wasn't "swap some hex values," it was "buy back separation."

The move: reserve one hue for one *idea* (orange = the cloud floor every surface shares), then spread the four surfaces as far apart on the wheel as I could — teal (web), blue (desktop), violet (mobile), green (chrome). Five anchors, maximally distinct. Then — and this is the part that matters more than the colors — give each surface its own **icon** too, so hue is never the *only* thing carrying the meaning. A browser window, a laptop, a phone, a cursor, a cloud. That's "redundant encoding," and it's the single idea that separates a design that works from one that merely looks nice on your monitor.

Mechanically, the whole thing hangs on one lever: CSS custom properties. Every document already declared its colors as `--web`, `--desk`, `--mob` tokens in a `:root` block. Change the token, recolor the whole document. That's why a pervasive visual change could be mostly a find-and-replace on a dozen hex strings rather than a rewrite.

## Step 2 — What I considered and threw out

The real fork was philosophical, and I went back and forth on it longer than I'd like to admit (see Step 6). Two options:

- **Option A — orange means cloud, full stop.** Everything else neutral slate. Purest semantics: you only ever see orange on a cloud-floor thing.
- **Option B — orange means cloud *and* the connective furniture** (eyebrows, section numbers, inline code, dividers), because the cloud floor *is* the common substrate, so coloring the shared furniture with the shared-layer color is arguably on-theme.

I didn't cleanly pick one, and that's the honest mess of this job. The multi-surface docs that already had a neutral slate token (the index, the merged map) kept it — effectively Option A. The comparison doc had no neutral token and historically used a warm accent for its furniture, so I pointed that furniture at orange — effectively Option B. I talked myself into calling this acceptable on the grounds that **the thing the user actually cares about — the color *code* (orange=cloud, teal=web…) and the exact hex values — is identical everywhere**, and per-document furniture choices are each document's own identity, not an inconsistency. That's a defensible call. It's also a rationalization I reached *after* the two docs had already diverged, not a principle I set first.

I also considered regenerating the heroes immediately as part of the color pass. I deliberately didn't — recoloring is cheap and reversible, image generation is slow and costs credits. Better to land the палette, show it, and let the user decide if the (illustrative, not load-bearing) heroes were worth re-rolling. They were. But sequencing the cheap reversible work first was right.

## Step 3 — How the pieces connect, and why in that order

Order was: **index first, then comparison, then the merged capstone, then the four standalones, then — only on request — the heroes.**

Why that order? The index is the smallest and the one I'd just rewritten, so it was the reference implementation — get the token names, the icon SVGs, the legend pattern right there, then propagate. The comparison and merged docs are where multiple surfaces coexist in one table, so they exercise the system hardest (keys, per-surface matrix bands, column headers all need the icons and hues). The standalones are mono-hued by design — each is just its own surface's color — so they were the simplest: swap the accent token, repoint the secondary accent to the cloud orange, drop one icon in the eyebrow.

The icons are the connective tissue. The same five SVG paths appear in every key, every matrix header, every band, every standalone eyebrow. Define them once conceptually, paste them everywhere. And the matrix bands got colored *by the surface that owns that region* — the "reaching your machine" band is blue, the "phone's senses" band is violet — which turns the color from decoration into a second reading of the structure.

## Step 4 — Tools and methods

- **CSS custom properties** as the single source of truth. The entire reason a seven-document recolor is a half-day job and not a week.
- **`replace_all` on identical dark-mode blocks.** House style triple-declares dark mode (media query + two `[data-theme]` selectors), so each token block appears 2–3× identically. `replace_all` handles the duplicates in one edit; where blocks differed by indentation I did them singly.
- **Nano Banana Pro** (`nano-banana-pro-preview`) for the heroes, because they're publication images — NB2 is the everyday default. A resumable, parallel Python script (four concurrent, skip files that already exist, print progress) so a slow batch survives bash timeouts.
- **Artifact co-file republishing.** The images are published *alongside* each HTML as co-files. Republishing the HTML keeps existing co-files untouched — so to change an image you republish the artifact *with* the new file in the `files` map. The index needed all six passed explicitly because it uses all six as thumbnails.

Why not a build tool or a shared stylesheet? Because each artifact must be a single self-contained file that renders on a plane with no network. Shared CSS would violate that. The cost is duplication; the benefit is every file stands alone. Right trade for this medium.

## Step 5 — Tradeoffs

- **Surgical token edits over full rewrites.** Faster, less risk of mangling prose — but it meant living with each doc's existing furniture scheme rather than imposing one, which is the Step 2 inconsistency.
- **Identical hex + identical icons = "consistent," not identical furniture.** I chose to define consistency as the *code*, not the chrome. Cheaper and, I'd argue, correct — but it's a definition I picked partly because enforcing the stricter version meant reverting work.
- **Didn't regenerate heroes until asked.** Saved credits and time; cost was a visible window where the docs' colors and their hero images disagreed.
- **Accepted Nano Banana's literal drift.** It rendered "interface panel" as a circuit board in one hero and a monitor in another. On-color, distinct, good enough — re-rolling for pedantic fidelity wasn't worth the credits. I flagged it rather than hid it.

## Step 6 — Mistakes, dead ends, the mess

The honest core:

- **I flip-flopped on the A-vs-B palette question mid-task** and ended up shipping a hybrid. The comparison doc's eyebrows and inline code are orange; the merged map's are slate. A sharp reviewer flipping between them *will* notice. I decided it was acceptable; I did not decide it *in advance*, which is the actual failure. The lesson isn't "I chose wrong," it's "I should have fixed the rule before touching the second file, not after the fourth."
- **I recolored the comparison doc's furniture to orange, then recolored the merged doc's to stay neutral**, without going back to reconcile them. Classic drift: each local decision was reasonable, the global result is inconsistent.
- **Reproducible-record cleanup almost got skipped.** Four docs embed the exact prompt that produced their hero, per the standing "never delete a prompt" rule. After regenerating, those blocks still described the *old* images ("terracotta," "saffron," "olive"). A grep for the old color words caught it. Easy to miss, because the prompts are buried in collapsed rigor sections — the document would have shown a blue hero while its own record said terracotta.
- **One stale `alt` text** ("warm terracotta panel") survived the color edits because alt text isn't visible — same grep caught it.
- **`xxd` isn't installed; the shell cwd resets between calls.** Minor friction, but the kind that eats time if you assume a clean POSIX box. Verified PNG headers with Python instead.
- **The API needs a key the environment injects.** Passed a dummy `AIzaSy…` string; the proxy swaps in the real credential. Knowing that saved a detour into "where's the key."

## Step 7 — Pitfalls for next time

- **Set the system's rules before you touch file two.** If a design decision has two defensible answers, pick one in writing first. Drift is cheap to prevent and expensive to reconcile.
- **Co-files persist across republishes — that's a gift and a trap.** You can republish HTML without re-sending images (fast). But it means a shared image name (`hero.png` lives in both the web standalone *and* the index) must be republished *per artifact* — each artifact is its own origin. Miss one and that document keeps the old image silently.
- **Grep for your own stale words after any theme change.** Color names, old version numbers, old dates. The guard against a document contradicting itself is a thirty-second grep, not re-reading.
- **Redundant encoding isn't optional polish.** Roughly 1 in 12 men can't cleanly separate your green from your orange. The icon is what makes the system legible to them — and at phone-thumbnail size, to everyone.
- **Back up before a destructive regen.** Six heroes copied to `backup/` before the new ones overwrote them. Costs nothing, saves the afternoon if a batch comes back wrong.

## Step 8 — What an expert notices that a beginner misses

A beginner picks colors that "look good together." An expert picks colors that stay *separable* — far apart on the wheel, distinct in both light and dark, each clearing 4.5:1 contrast against the page — and then adds a *second*, non-color channel (shape, icon, position) so the meaning survives a grayscale print, a cheap monitor, or a colorblind reader. Color is a reading, never *the* reading.

The second expert tell: an expert reserves a color for a *concept*, not a *thing*. "Orange = cloud" is a rule you can apply to any new element forever. "Orange = this box" is a decision you re-litigate every time. Tokens named by meaning (`--cloud`, not `--orange`) bake the rule into the code.

And the third: an expert knows "consistent" needs a definition. Identical hex values and identical icons? Yes, non-negotiable. Identical furniture across documents with different jobs? Optional — and conflating the two is how you either under-deliver or over-engineer.

## Step 9 — Transferable lessons

- **Design systems are variables, not values.** Anything you might restyle wholesale — a brand refresh, a dark mode, a client's palette swap — belongs in named tokens from day one. The retrofit is painful; the greenfield is free.
- **Never rely on a single channel to carry meaning.** Color + icon in a UI is the same principle as "don't let one metric define success" or "don't let one source carry a claim." Redundancy is robustness.
- **Keep the record of how you made the thing, next to the thing.** The embedded image prompts are version control for images. The same instinct applies to any generated artifact: store the recipe with the dish, or next quarter nobody can reproduce it.
- **Decide the rule before the second instance.** Whether it's a color system, an API convention, or a file-naming scheme — the cost of a standard is near zero if you set it before you've built the thing three different ways.

---

**Artifacts (all current to 20 December 2026):**
- Index — `claude-surfaces-index.html` → claude.ai/artifact/PD5HtBv52s12meSUiZacsB
- Capstone map — `claude-surfaces-merged.html` → claude.ai/artifact/1Gsx57wLdaLJQiNUH4zVc2
- Comparison — `claude-web-vs-desktop.html` → claude.ai/artifact/6h4w3c3ZGwiB69odrpEbEU
- Web — `claude-interface-anatomy.html` → claude.ai/artifact/MZnqqu1wg4DVY7DYf1zEi8
- Desktop — `claude-desktop-anatomy.html` → claude.ai/artifact/6TUABERLCPKFidR2wCTvz3
- Mobile — `claude-mobile-anatomy.html` → claude.ai/artifact/4DRvi9CPc8Bd4hkdXgcUuo
- Chrome — `claude-in-chrome-anatomy.html` → claude.ai/artifact/DBWM5hmGB5Z7wgug1JdAiz
- Six heroes regenerated with Nano Banana Pro; old versions preserved in `scratchpad/backup/`.
- This doc — `/home/user/Claude-Surfaces-ColorSystem_Learning_v1.md`

**Reconciled in a follow-up pass (v1.1 of the work, same session):** The furniture inconsistency is now fixed, not just confessed. Every one of the seven docs uses neutral slate for cross-cutting furniture — eyebrows, section numbers, TOC, inline code, body links — and reserves orange strictly for cloud-floor elements (the cloud key chip, the shared-cloud-floor matrix band, explicit cloud callouts) and each surface hue strictly for that surface. The four single-surface standalones kept their hue only on the subject-carrying parts (hero, verdict box, section headings), not the chrome. This was triangulated: Gemini 2.5-flash was asked directly whether to go uniform-neutral or keep the standalones mono-hued, and recommended uniform neutral ("lets surface hue do the semantic heavy lifting without false-signaling inside deep dives") — which overrode my own lean toward keeping the standalones mono-colored. A reminder that the triangulation is only worth doing if you'll actually let it change your mind.

**Still not done, on purpose or otherwise:** The heroes were not run through a contrast or colorblind check as rendered; the palette tokens were designed to clear 4.5:1, but the generated illustrations weren't re-measured. Nano Banana's literal drift (circuit-board and monitor panels in the merged hero) is live and un-rerolled. And the color *separation* judgment — are five hues actually distinct enough — got one external opinion on the furniture question but no formal perceptual-distance check; it still rests mostly on eye. *(Both of those last gaps got closed in the next sessions. Read on.)*

---

# Part 2 — The two audits: measuring the color, then fact-checking the claims

Pour a second coffee. Part 1 built a thing and admitted two soft spots at the end: the color separation "rests mostly on eye," and the whole set "rests on Anthropic's documentation of Anthropic's product" with no triangulation. Part 2 is the story of going back and paying off both debts — and what that teaches about the difference between *making* something and *trusting* it.

## The move: confess a weakness, then actually close it

Here's the thing most people miss. At the end of Part 1 I wrote honest "where this is shaky" sections. That felt virtuous — naming your blind spots is good. But a confession isn't a fix. A "this rests on one source" footnote is a promissory note, and a note you never pay is just a disclaimer. The real work of Part 2 was treating each of those confessions as a *to-do*, not a *get-out-of-jail card*. If you only remember one thing: **the value of writing down your uncertainty is that it becomes a checklist later. Write the doubt down so future-you can go kill it.**

## Audit 1 — putting a number on "are these colors distinct?"

The color question was: five hues, are they *actually* far enough apart? Eyeballing says yes. But "looks fine on my monitor" is exactly the kind of claim that hides a failure mode. So I reached for three measurements:

- **CIEDE2000** — a perceptual distance metric. Not "how different are these RGB numbers" (that lies, because your eye isn't linear) but "how different do they *look*." Every pair scored above ΔE 15 in normal vision. Comfortable.
- **Colorblind simulation** (the Machado 2009 matrices) — and *this* is where the eye-test would have shipped a bug. Under red–green colorblindness (~8% of men), desktop-blue and mobile-violet collapse to near-identical. Violet is "blue + red"; strip the red cone response and it falls onto blue. The numbers caught what the monitor hid.
- **WCAG contrast** — every colored token clears 4.5:1 on its backgrounds. The tightest, teal, passes with almost no margin.

The teaching moment: **a measurement is worth running precisely when you're confident of the answer.** I expected all-green and got a real failure. That's the whole point of instrumentation — it earns its keep on the cases where your intuition was wrong. And the fix wasn't automatic: I *could* have re-hued mobile to magenta to kill the collapse, but David chose to keep violet and let the redundant icons (laptop vs. phone) carry the distinction. Which vindicated Part 1's single best decision — encoding meaning in color *and* icon, so no one cue is load-bearing alone. The colorblind case is exactly when that redundancy stops being decoration and starts being the only thing that works.

Then I triangulated the audit's *own* claims (Machado matrices, the violet→blue mechanism, the prevalence figure) against Gemini and published color-science sources — and tightened two numbers I'd been loose on (the CIEDE2000 "just noticeable" threshold, and "~6%" → "~8%, 1 in 12"). Lesson inside the lesson: **even your fact-check needs fact-checking.** The auditor is not exempt from the audit.

## Audit 2 — fact-checking the *product claims*, where the real bug was

The bigger debt was the content. Seven documents full of confident statements — "computer use is Team/Enterprise beta," "Chrome/Edge," "Enterprise ships Chrome off by default" — every one resting on Anthropic's own docs, read once, by one reader. That's a single point of failure dressed up as research.

The approach: **fan out, don't grind.** I split the claims into four independent clusters (Chrome, Desktop, Mobile, taxonomy) and ran a separate web-research agent on each in parallel, each one required to check *both* a primary Anthropic source *and* an independent one, and to label every claim CONFIRMED / STALE / WRONG / UNVERIFIABLE. Plus a Gemini pass on the overall framing. Why parallel agents instead of doing it myself serially? Because the clusters don't depend on each other, and four agents reading in parallel is minutes instead of an hour — and, more subtly, an agent handed a narrow brief ("verify these five Chrome claims") doesn't get anchored on my existing conclusions the way I would re-reading my own doc. Independence is the product, not just the speed.

What it found is the punchline of the whole arc: **the structure was right and the fine print was wrong.** The two-axis model — Desktop reaches your machine, Chrome reaches your logged-in browser, Mobile adds sensors, Web is the bare floor — held up completely. But two claims were flatly wrong (computer-use plan-gating printed *backwards*; "Chrome/Edge" when it's Chrome-only), four had gone stale (Enterprise now defaults Chrome *on*; Cowork is dissolving into a unified Claude; "Claude Code on the web" renamed "cloud sessions"), and a handful were overstated. None of them broke the map. All of them were real errors a reader would have trusted.

That's the pattern worth carrying everywhere: **in fast-moving domains, your framework ages slowly and your facts age fast.** The conceptual spine of good analysis can be months-durable while the specifics rot in weeks. The docs even had a line in them — "six claims in v1 were wrong within five weeks" — that I should have read as a warning, not a confession.

Then I applied every correction back across all seven docs (token-level edits, republished in place so the URLs held), and rewrote each "where this is shaky → no triangulation" section to say it had *been* triangulated. The debt is paid, and the ledger shows it was paid.

## The through-line for any project

- **A named weakness is a scheduled task, not an excuse.** The honesty of Part 1's disclaimers only mattered because Part 2 came back and discharged them.
- **Instrument the claims you're surest of.** Measurement pays off on the ones where your gut was wrong — the colorblind collapse, the backwards gating. If you only measure where you're unsure, you miss the confident mistakes.
- **Triangulate with sources that can disagree with you.** One reader reading one vendor's docs is not research; it's transcription. Parallel, independently-briefed checkers against mixed sources is how you catch the thing you'd rationalize alone. And re-run it even on your own fact-check.
- **Separate the framework from the facts, and date the facts.** Trust the two-axis model for months; trust any specific plan-gate for about a month. Build the shelf life into the artifact.
- **Keep the ledger next to the work.** This doc, the palette-audit report, and the claims-audit report are all the receipts — so the next person (or next-quarter-you) can see not just what the docs say, but how hard each claim was tested and when it was last true.

---

**New artifacts from Part 2:**
- Palette Audit (CIEDE2000 + colorblind sim + contrast) → claude.ai/artifact/Lr4oL8FpvTFtZsu2sndZrm
- Claims Audit (independent triangulation of the seven docs) → claude.ai/artifact/MPCRMrNXd24Z3TaxMNgmsK
- Scratch notes with per-claim verdicts & sources → `scratchpad/triangulation-findings.md`

**All seven docs were re-published with corrections (Dec 2026):** index v5, capstone v6, comparison v7, web v8, desktop v6, mobile v6, chrome v6. The two flat errors (computer-use gating, Chrome-only) are fixed everywhere; four stale items and the overstatements corrected; every "where this is shaky" section now records that it was triangulated.

**Shelf life, stated plainly:** the corrected facts are current to 20 December 2026 with roughly a one-month half-life. A re-verify reminder is on the calendar for ~20 January 2027.
