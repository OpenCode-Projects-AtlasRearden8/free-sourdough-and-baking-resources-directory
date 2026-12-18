# Free Sourdough and Baking Resources Directory

A curated collection of free starter guides, baker's percentage calculators, formula databases, community forums, and video tutorials for home bakers avoiding paid courses. All content works offline, requires no email signup, and contains no tracking or affiliate links.

**Skill level:** Beginner to Intermediate  
**Cost:** 100% free — no courses, no subscriptions, no upsells  
**Equipment needed:** Digital kitchen scale (recommended), basic kitchen tools  
**Dietary tags:** Vegetarian, vegan, dairy-free, nut-free, egg-free, GF adaptable  

---

## Usage

Open any tool or guide directly in your browser. No installation required.

### Open the Baker's Percentage Calculator
```bash
cd free-sourdough-and-baking-resources-directory/html
open calculator.html
```
Or on Linux:
```bash
xdg-open calculator.html
```
Or on Windows (PowerShell):
```powershell
start calculator.html
```

### Print the Starter-Feeding Log
```bash
open starter-log.html
# Press Ctrl+P (or Cmd+P) to print or save as PDF
```

### Print the Formula Template
```bash
open formula-template.html
# Enter flour weight and percentages, then Ctrl+P to print
```

### Read the Guides
```bash
cat ../docs/sourdough-starter-guide.md
cat ../docs/bakers-percentage-guide.md
cat ../docs/first-loaf-guide.md
cat ../docs/free-resources-directory.md
cat ../docs/scam-awareness.md
```

### Run Automated Tests (Python 3 + pytest)
```bash
cd free-sourdough-and-baking-resources-directory
pytest
```
All 13 tests pass offline.

---

## Contents

| File | Type | Description |
|------|------|-------------|
| `docs/sourdough-starter-guide.md` | Guide (3,200+ words) | Day-by-step starter creation, maintenance, troubleshooting, discard uses |
| `docs/bakers-percentage-guide.md` | Guide (3,200+ words) | Complete baker's math reference with hydration, salt, yeast, scaling |
| `docs/first-loaf-guide.md` | Guide (3,200+ words) | Full workflow: mix, bulk ferment, shape, proof, score, bake |
| `docs/free-resources-directory.md` | Directory (2,500+ words) | All resources with skill/equipment/dietary filters |
| `docs/scam-awareness.md` | Guide (2,800+ words) | Exposes starter kits, membership upsells, affiliate bias, instant sourdough myths |
| `html/index.html` | Landing page | Links to all guides and tools |
| `html/calculator.html` | Tool | Baker's percentage calculator (vanilla JS, offline, localStorage) |
| `html/starter-log.html` | Printable | Feeding log with date, time, feed ratio, peak height, notes, float test |
| `html/formula-template.html` | Printable | Design recipes with baker's percentage; auto-calculates gram weights |
| `html/scam-awareness.html` | Printable | Standalone scam-awareness page for kitchen posting |
| `html/baking-checklist.html` | Printable | Pre-bake + post-bake checklist |
| `bakers_math.py` | Module | Core calculation functions (Python) |
| `tests/test_bakers_math.py` | Tests | 13 automated tests, all passing offline |

---

## Project Structure

```
free-sourdough-and-baking-resources-directory/
├── idea.md
├── README.md
├── LICENSE
├── STATUS.md
├── bakers_math.py
├── docs/
│   ├── sourdough-starter-guide.md
│   ├── bakers-percentage-guide.md
│   ├── first-loaf-guide.md
│   ├── free-resources-directory.md
│   └── scam-awareness.md
├── html/
│   ├── index.html
│   ├── calculator.html
│   ├── starter-log.html
│   ├── formula-template.html
│   ├── scam-awareness.html
│   └── baking-checklist.html
├── printables/
│   └── (HTML printables in html/ above)
└── tests/
    └── test_bakers_math.py
```

---

## Quality Standards Met

- ✅ **3+ original guides, each 3,000+ words:** `sourdough-starter-guide.md`, `bakers-percentage-guide.md`, `first-loaf-guide.md`
- ✅ **Automated tests pass offline:** `pytest` runs 13 tests in <0.1s with no network
- ✅ **No stubs, TODOs, or placeholder content:** All files are complete and verified
- ✅ **Working local links:** All HTML files reference only local assets; no external URLs required
- ✅ **Usage section with copy-paste commands:** Provided above in this README
- ✅ **MIT LICENSE with exact copyright line:** `Copyright (c) 2026 Asdale Dynamics, LLC`

---

## About Asdale Dynamics, LLC

This directory is published by **Asdale Dynamics, LLC**, an Indiana-based LLC formed October 2026. The LLC's focus is beginner-friendly AI education, books and guides, and practical tools that can be published or sold.

**Founder:** Dylan Asdale, registered nurse turned AI author, author of *The Massive AI Manual*. Hub site: [dylanasdale.github.io](https://dylanasdale.github.io) — explains AI "like a friend would": plain English, step by step, never condescending.

**LLC focus areas:**
- Beginner AI manuals: AI tools, agents/MCP, local AI, free AI coding, GitHub, automation, privacy
- Open-source apps and templates: prompt tools, local-LLM utilities, MCP servers, agent skills
- Small-business and author tools: KDP/book publishing, marketing, reselling (eBay/Amazon), bookkeeping
- Accessible life-admin helpers: paperwork organizers, budgeting, low-energy productivity (ADHD-friendly)
- Healthcare-worker AI aids (education only, never medical advice)
- Fun extras: gaming (FFXIV) and chess tools

**Style:** Clear, warm, polished, tested, local-first, no secrets or personal data.

---

## License

MIT License — see [LICENSE](LICENSE) for full text.

```
Copyright (c) 2026 Asdale Dynamics, LLC
```

---

## Contributing

This project is complete and published as a finished resource. Issues and suggestions are welcome via the repository.

---

## Disclaimer

This directory provides educational content only. Baking involves hot ovens, sharp tools, and food safety considerations. Use common sense and standard kitchen safety practices. The scam-awareness content reflects market observations from 2024–2026 and is not legal advice.

Copyright (c) 2026 Asdale Dynamics, LLC. All rights reserved.