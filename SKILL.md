---
name: youtube-content-creator
description: Plan, outline, script, and produce evergreen faceless YouTube videos for the First Principles Loop channel. Use when drafting video outlines, voiceover scripts, storyboard B-roll tables, reusable checklist infographics, companion cheat sheets, thumbnails, or episode production packages across systems auditing, quality control, cycling engineering, food science, local AI, and film or story competence analysis.
license: Apache-2.0
metadata:
  channel: First Principles Loop
  version: 1.0.0
---

# YouTube Content Creator

Create structured, analytical, faceless YouTube video packages for **First Principles Loop**. This skill standardizes episode architecture, voiceover pacing, visual storyboard cues, reusable checklist infographics, and companion cheat sheets.

## When to Use

- Drafting a new episode outline or multi-act video structure for First Principles Loop
- Writing timecoded spoken voiceover scripts with B-roll and motion-graphic storyboard cues
- Designing reusable first-principles audit rubrics, checklist infographics, or companion Markdown/PDF cheat sheets
- Planning titles, thumbnails, hooks, or production checklists for analytical videos

## Progressive Disclosure & Bundled Resources

Read the bundled files in this skill directory only when needed for the active production step:

- `references/channel-style-guide.md` — Read when drafting scripts, thumbnails, or fair-use visual cues to enforce vocal cadence, dark-slate visual branding, and content-ID safeguards.
- `assets/episode-outline-template.md` — Read when starting a brand-new episode outline from scratch.
- `assets/storyboard-script-template.md` — Read when formatting timecoded voiceover and motion-graphic cue tables.
- `assets/audit-checklist-template.md` — Read when building a 5-point First Principles infographic rubric or companion half-sheet cheat sheet.
- `scripts/scaffold_episode.py` — Run locally via Python 3 to initialize a new episode directory (`epXX-slug/`) pre-populated with outline, script, and cheat-sheet Markdown files.

## Core Channel Standards

- **Format & Pacing:** Target 12 to 20 minute complete evergreen videos (never split a single topic into fragmented 5-minute parts). Pace spoken voiceover at 145 to 155 words per minute.
- **Voice & Tone:** Faceless, calm, objective, and matter-of-fact—like a quality engineer conducting a root-cause systems audit rather than a casual vlogger or ranting reviewer.
- **Analytical Lens:** Deconstruct every topic (fiction, cycling aerodynamics, component cooking, local AI, or quality workflows) down to its first principles, failure modes, and repeatable protocols.
- **Visual & Fair Use Discipline:** Keep copyrighted video clips under 4 to 5 seconds with continuous graphic overlays, text callouts, or crop/zoom framing so visuals remain transformative commentary. Pair visual transitions with subtle UI audio cues for viewers watching at 1.25x to 1.5x speed.

## Production Workflow

### 1. Episode Architecture (4-Act Loop)

Structure every video outline around four clear acts (see `assets/episode-outline-template.md`):

- **Act I: The Hook & System Definition (0:00 - 2:30)**
  - **Cold Open (0:00 - 0:45):** Present a sharp contrast, concrete failure mode, or counterintuitive data point immediately.
  - **Channel Thesis (0:45 - 1:30):** Connect the topic to First Principles Loop's core mission of reverse-engineering systems to root mechanics.
  - **Framework Reveal (1:30 - 2:30):** Introduce the 4 to 6 First Principles rubric and scoring criteria (`PASS`, `PARTIAL`, `FAIL`).
- **Act II: Baseline & Passing Mechanics (2:30 - 6:30)**
  - Analyze where the system, story, or workflow succeeds under first principles, supported by concrete examples and operational details.
- **Act III: Failure Modes & Root-Cause Audit (6:30 - 11:30)**
  - Diagnose where the system breaks down, isolate variables, identify anti-patterns (such as "idiot plot" bottlenecks or single points of failure), and account for valid edge-case exceptions.
- **Act IV: The Refactor & Closing Loop (11:30 - 15:00)**
  - Propose a concrete protocol redesign or actionable takeaway, compare against high-performing benchmarks, and direct viewers to the downloadable companion cheat sheet.

### 2. Reusable Checklist Infographic & Cheat Sheet

For every episode, build a standardized 5-row Markdown audit table using `assets/audit-checklist-template.md`. This serves both as the on-screen infographic blueprint and the companion half-sheet PDF/Markdown lead magnet.

### 3. Timecoded Voiceover & Storyboard Script

When scripting any act, output a three-column Markdown table (`Time`, `Visual / B-Roll & Motion Cue`, `Spoken Voiceover (VO)`) following `assets/storyboard-script-template.md`.

### 4. Packaging & Pre-Publish Checklist

- **Title:** Clear, curiosity-driven, and systems-focused (e.g., *"Auditing 'From' Through First Principles: Why Competent Stories Fail"*).
- **Thumbnail Concept:** High-contrast dark slate background, maximum 3 to 4 words of bold text, and one clear visual anchor (such as a `PASS / FAIL` audit stamp or system diagram).

## Gotchas

- Never pad scripts with greetings, channel housekeeping, or "like and subscribe" interruptions before delivering value in the cold open.
- Never leave analytical claims abstract; ground every principle in specific scenes, measurements, or concrete mechanisms.
- Avoid em-dashes inside teleprompter voiceover lines where periods or commas yield cleaner vocal cadence.
