# Personal Shopper

**A Claude skill that investigates a purchase the way a careful buyer would: it finds the candidates and the stores that sell them, grades the stores, works out what each option really costs, and reads the reviews for what breaks.**

Most shopping content online is written by someone who earns money when you click "buy". This skill makes Claude the one party in the process that is paid by nobody. Its instructions say that "don't buy" and "buy the cheaper one" are always valid answers, and that a recommendation must never be inflated to feel useful.

Ask an ordinary question:

```text
Which robot vacuum should I get for a small flat with a cat?
```

Claude asks a few short questions (what it is for, budget, must-haves, country, urgency), does the research on the live web, and returns a report that ends in one definite recommendation.

## What you get

| Section of the report | What it tells you |
|---|---|
| **Candidates at a glance** | Up to five options in one table: the specs that matter for your use, the best total price, the store and its grade, and the review consensus in one line. |
| **Per-candidate honest read** | Strengths for your job, weaknesses, and the failure modes owners report, each with the number of independent sources behind it. |
| **Where to buy each** | Stores compared side by side, with A/B/C grades and prices that carry a link and the date they were fetched. |
| **Recommendation** | One pick, reasoned from your own answers, plus a runner-up and the exact condition under which the runner-up wins. |
| **Wait or buy now** | Where the product is in its refresh cycle, and the next sale seasons in your country. |
| **Confidence** | How sure the verdict is, and which missing evidence would change it. |

See a complete [example report](docs/example-report.md). It is illustrative: the products, stores and prices in it are invented to show the shape.

## The rules it works by

| Rule | Why |
|---|---|
| Products and stores are two separate searches. | A great product from a store that never ships it is a bad purchase. |
| Every store gets an A, B or C grade, and price and grade stay in separate columns. | A 10% discount on gray-market stock with no local warranty is usually a worse deal. One blended "score" would hide that. |
| Every price has a source link and a fetch date. | Prices go stale in days. An undated price is a rumor. |
| Imports are compared at total landed cost. | Shipping, customs, VAT and payment surcharges often erase a cheaper sticker price. |
| Every candidate has a stated weakness. | No weakness means the research is incomplete, not that the product is flawless. |
| A failure mode counts as confirmed only with three or more independent sources. | Below that it is reported as "isolated reports". |
| Affiliate listicles get near-zero weight. | The verdict rests on measured testing, long-term reviews, hands-on reviewers and owner communities. |
| The store landscape is researched for your country. | The skill ships no store list. It builds a market profile for wherever you are buying. |
| Effort scales with the stakes. | A phone charger gets a quick pick; a laptop gets a full investigation. |

[How it works](docs/how-it-works.md) explains every phase and the reasoning behind it.

## Install

**Claude apps (web and desktop).** Download [`personal-shopper.zip`](https://github.com/MstrPxl/personal-shopper/releases/latest/download/personal-shopper.zip) from the latest release, then go to **Customize → Skills → + → Create skill → Upload a skill** and choose the zip. Code execution must be on for skills to work.

**Claude Code, as a plugin.** Inside a session:

```text
/plugin marketplace add MstrPxl/personal-shopper
/plugin install personal-shopper@mstrpxl-personal-shopper
```

**Claude Code, as a plain folder.**

```bash
git clone https://github.com/MstrPxl/personal-shopper.git
mkdir -p ~/.claude/skills
cp -r personal-shopper/skills/personal-shopper ~/.claude/skills/
```

**Other agents that read Agent Skills.**

```bash
npx skills add MstrPxl/personal-shopper
```

Windows commands, project-only installs, updating and removing are in the [installation guide](docs/installation.md).

## Use

Ask about a purchase in your own words. The skill is written to pick up questions such as "which X should I get", "best X for Y", "is X worth it", "X vs Z", "where is X cheapest" and "should I buy this now or wait", and a product link shared with a request for an opinion. To call it by name, type `/personal-shopper` (when installed as a plugin: `/personal-shopper:personal-shopper`).

A request that already answers the opening questions gets no questions back:

```text
/personal-shopper I need a 27-inch monitor for programming and some photo editing.
Budget 400 USD, hard limit. It must have USB-C with 65 W charging; a height-adjustable
stand would be nice. I'm buying in Germany. No rush, I can wait for a sale.
```

For a small purchase, say "just tell me" and you get the short version: a comparison table, a pick, wait-or-buy advice and one caveat.

The [usage guide](docs/usage.md) covers the opening questions, the two depth modes and how to read the report.

## Requirements and limits

- **Web access is required.** The skill depends on live search and on reading pages. Without them Claude cannot check prices, stores or reviews, and the skill forbids filling those gaps from memory.
- **Prices are snapshots.** Each one is dated. Open the linked page before you pay.
- **It reads what is public.** It cannot see member-only prices, confirm that a particular unit is genuine, or guarantee stock.
- **It researches; you decide and you buy.** It places no orders. It is product research, not financial advice.
- **It is not for** selling, building e-commerce sites, or business procurement.

## Documentation

| Page | What is in it |
|---|---|
| [Installation](docs/installation.md) | Every way to install, update and remove the skill, and what to check if it does not load. |
| [Usage](docs/usage.md) | How to ask, the five opening questions, quick-pick and deep-dive, reading the report, example requests. |
| [How it works](docs/how-it-works.md) | The seven phases, store grading, source tiers, the validation checklist, and why each rule exists. |
| [Example report](docs/example-report.md) | A full deep-dive report and a quick-pick, with invented data. |
| [Customizing](docs/customizing.md) | The values you can change (thresholds, source tiers, report template) and how to add category knowledge. |
| [FAQ](docs/faq.md) | Short answers on countries, trust, stale prices, triggering and limits. |

## Repository layout

```text
skills/personal-shopper/     the skill: copy this folder to install by hand
  SKILL.md                   the instructions Claude follows
  references/
    market-discovery.md      how to profile any country's stores, taxes and sales
docs/                        the documentation listed above
scripts/package.py           checks the skill and builds the release zip
.claude-plugin/              manifest that makes the repo installable as a Claude Code plugin
CHANGELOG.md  CONTRIBUTING.md  LICENSE
```

## Contributing

Reports of where the skill went wrong are the most useful contribution: the request you made, what it concluded, and what the right answer turned out to be. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

- **Ali AlQahtani** ([@MstrPxl](https://github.com/MstrPxl)): creator and maintainer
- **Claude** (Anthropic): co-author

## License

[MIT](LICENSE)
