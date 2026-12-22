# The AI-native SDLC playbook

[![License: MIT](https://img.shields.io/github/license/seyhunak/ai-native-sdlc-playbook?color=1F55D6)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/seyhunak/ai-native-sdlc-playbook?logo=github&color=1F55D6)](https://github.com/seyhunak/ai-native-sdlc-playbook/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/seyhunak/ai-native-sdlc-playbook?logo=github&color=1F55D6)](https://github.com/seyhunak/ai-native-sdlc-playbook/forks)
[![Open issues](https://img.shields.io/github/issues/seyhunak/ai-native-sdlc-playbook?logo=github&color=1F55D6)](https://github.com/seyhunak/ai-native-sdlc-playbook/issues)
[![Last commit](https://img.shields.io/github/last-commit/seyhunak/ai-native-sdlc-playbook?logo=github&color=1F55D6)](https://github.com/seyhunak/ai-native-sdlc-playbook/commits/main)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-1F55D6)](CONTRIBUTING.md)

[![Built with Claude Code](https://img.shields.io/badge/Built_with-Claude_Code-D97757?logo=claude&logoColor=white)](https://claude.com/claude-code)
[![Co-authored by Claude Opus 5.6](https://img.shields.io/badge/Co--authored_by-Claude_Opus_5.6-D97757?logo=anthropic&logoColor=white)](https://github.com/seyhunak/ai-native-sdlc-playbook/commits/main)

A practical guide to running software delivery when agents do most of the execution and people own the decisions. It comes as a 17-page PDF, a 19-slide deck you can edit and present, and a 75-second GIF of the slides.

**[Read the playbook (PDF)](AI-native-SDLC-playbook.pdf)** · **[Download the slide deck (PPTX)](https://github.com/seyhunak/ai-native-sdlc-playbook/raw/main/AI-native-SDLC-playbook.pptx)** · **[Open the animated version (GIF)](AI-native-SDLC-playbook.gif)**

![Animated preview of all 19 slides, from the five rules through the evidence, operating model, risk tiers and 90-day plan](AI-native-SDLC-playbook.gif)

## The idea

Agents have made code cheap to write. They have not made it cheap to know whether the code is right. An AI-native software development lifecycle (SDLC) is built around that second problem.

1. **Scale verification before generation.** If checks and reviewers are already full, more code only lengthens the queue.
2. **Start every change with testable criteria.** An agent cannot reliably meet a goal that nobody could test.
3. **Treat context like code.** Conventions, decisions and constraints live in the repo, have owners and are reviewed.
4. **Match human attention to risk.** A docs fix and a payments change should not wait in the same line.
5. **Measure what survives.** Count changes that reach production and stay there, not lines or pull requests produced.

## How it works

Work moves through agents by default and stops at four gates, where a person accepts or rejects evidence.

| Gate | After | The person decides |
|---|---|---|
| **G1** | Spec | Do the criteria describe the right behavior? |
| **G2** | Plan | Does the approach fit the architecture? |
| **G3** | Verify | Is this change acceptable, given the evidence? |
| **G4** | Release staging | Is it safe to continue the rollout? |

After release, incidents become new tests and lessons update the context that agents work from.

How strict each gate is depends on the risk tier, which is set before work starts.

| Tier | Examples | Human review | Release |
|---|---|---|---|
| **0, routine** | Typos, comments, internal docs | Sampled after merge | Automatic |
| **1, standard** | Small feature, bug fix, changed tests | One engineer | Automatic, with alerts |
| **2, elevated** | New API version, schema change | Component owner | Staged, automatic rollback |
| **3, critical** | Access control, billing, data deletion | Two people, one from security or the domain | Staged, a person approves each stage |

## What's inside

| Topic | PDF page | Slide |
|---|---|---|
| Evidence on delivery, speed and security | 3–4 | 3–5 |
| Operating model and phase-by-phase contract | 5–6 | 6–7 |
| Spec template and testable criteria | 7 | 8 |
| Context and the agent instructions file | 8 | 9 |
| Build loop and verification ladder | 9 | 10 |
| Review capacity | 10 | 11 |
| Risk tiers | 11 | 12–13 |
| Permissions and security | 12 | 14 |
| Roles and decision rights | 13 | 15 |
| Metrics and cost per surviving change | 14 | 16 |
| 90-day rollout plan | 15 | 17 |
| Troubleshooting and maturity self-assessment | 16 | – |
| Checklist and sources | 17 | 18–19 |

The deck has speaker notes on every slide. Its charts, tables and diagrams are native objects, and its colors come from the theme, so you can rebrand it in PowerPoint.

## Sources

The playbook uses these published sources as references. The PDF cites all eight, and the slide deck cites the six from Faros AI, METR and Veracode.

| Source | What it is |
|---|---|
| [Google, 2025 DORA report announcement](https://blog.google/technology/developers/dora-report-2025/) | Survey of nearly 5,000 professionals |
| [The Register on the Stack Overflow 2026 survey](https://www.theregister.com/a/5301662) | Press coverage, not the survey itself |
| [Faros AI, The Acceleration Whiplash, 2026](https://www.faros.ai/research/ai-acceleration-whiplash) | Vendor telemetry, from the public page |
| [Faros AI, The Speed Trap: 8 takeaways, September 2026](https://www.faros.ai/blog/ai-speed-trap-takeaways) | Vendor telemetry, from the public summary |
| [METR, early-2025 randomized trial](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) | 16 developers, 246 tasks |
| [METR, February 2026 update](https://metr.org/blog/2026-02-24-uplift-update/) | 57 developers |
| [Veracode, Spring 2026 GenAI code security update](https://www.veracode.com/blog/spring-2026-genai-code-security/) | Vendor test of 80 tasks in four languages |
| [Veracode, 2026 GenAI Code Security Report, July 2026](https://www.veracode.com/blog/2026-genai-code-security-report-ai-risk) | Vendor report |

Web sources were read in December 2026. When you use the figures, keep these limits in mind:

- Faros AI and Veracode sell products related to their findings.
- The review-queue curve is a mathematical model, and the cost example uses invented numbers. Both are labeled.
- The gates, tiers, thresholds and rollout plan are this playbook's recommendations, not findings from these sources. Adjust them to your own context.

### Not affiliated

This is an independent project. It is not affiliated with, sponsored by or endorsed by any organization named here, including Google, The Register, Stack Overflow, Faros AI, METR, Veracode and Anthropic. Names and trademarks belong to their owners and are used only to identify sources and tools.

## Build it yourself

You need Node.js 18 or later and Python 3.9 or later. The PDF build downloads fonts from Google Fonts, so it needs a network connection.

```bash
npm install
npx playwright install chromium
npm run build
```

`npm run pdf` and `npm run deck` build one file at a time. Edit the content in these files:

```text
src/playbook/build.py    PDF content, diagrams and styles
src/playbook/render.js   Prints the PDF and reports layout overflow
src/deck/build.js        Slides, charts and speaker notes
```

## Contributing

Corrections, better evidence and lessons from real teams are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE). You can use, adapt and share the playbook and its source, including commercially, if you keep the copyright notice. Cited figures belong to their publishers.
