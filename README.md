# youtube-content-creator

An open **Agent Skill** (`agentskills.io` specification) for planning, outlining, scripting, and packaging evergreen faceless YouTube videos.

## Directory Layout

```text
youtube-content-creator/
├── SKILL.md                                # Core skill metadata & production workflow
├── README.md                               # Setup & GitHub installation instructions
├── references/
│   └── channel-style-guide.md              # Voice cadence, dark-slate palette & fair-use rules
├── assets/
│   ├── episode-outline-template.md         # 4-act episode outline starter
│   ├── storyboard-script-template.md       # Timecoded VO + motion-graphic cue table
│   └── audit-checklist-template.md         # 5-point infographic & half-sheet rubric
└── scripts/
    └── scaffold_episode.py                 # CLI helper to scaffold epXX folders
```

## Installation & Usage

### 1. Upload to GitHub
Push this folder to a public or private GitHub repository (for example, `github.com/<your-username>/agent-skills` under `skills/youtube-content-creator/`).

### 2. Install via `skills` CLI (VS Code, Gemini CLI, Claude Code, Codex)
```bash
npx skills add https://github.com/<your-username>/<your-repo> --skill youtube-content-creator
```

### 3. Scaffold a New Episode Locally
```bash
python3 scripts/scaffold_episode.py 02 "The Expanse Orbital Mechanics"
```
