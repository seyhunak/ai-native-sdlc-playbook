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

## About the evidence

The playbook cites Google's DORA research, the Stack Overflow developer survey, METR, Faros AI and Veracode. Full links are on the last page of the PDF.

- Faros AI and Veracode sell products related to their findings. Their figures come from public summaries, not the full reports.
- The Stack Overflow figures come from press coverage of the survey.
- The review-queue curve is a mathematical model, and the cost example uses invented numbers. Both are labeled.
- The gates, tiers, thresholds and rollout plan are recommendations, not research findings. Adjust them to your own context.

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
