# How it works

This page walks through the method in [`SKILL.md`](../skills/personal-shopper/SKILL.md) and [`references/market-discovery.md`](../skills/personal-shopper/references/market-discovery.md), phase by phase, with the reason for each rule. Those two files are the source of truth; if this page and the skill ever disagree, the skill is what Claude follows.

## The idea

The skill asks Claude to act as an independent buyer's researcher with no affiliate incentive. The test it sets for every recommendation is:

> Would I still say this if the user could see every source I read?

Two consequences follow. "Don't buy" and "buy the cheaper one" are always valid verdicts. And how much work goes into a question depends on what is at stake, which is why there are two depth modes.

## The flow

```mermaid
flowchart TD
    Q["Your question"] --> P0["Phase 0: Intake<br/>use, budget, must-haves, market, urgency"]
    P0 --> M{"Depth mode"}
    M -->|low stakes| QP["Quick-pick<br/>3 to 6 searches, 2 or 3 candidates"]
    M -->|high stakes| DD["Deep-dive<br/>3 to 5 candidates, full report"]
    QP --> MP["Market profile for your country"]
    DD --> MP
    MP --> P1["Phase 1: Discover products and stores, separately"]
    P1 --> P2["Phase 2: Grade each store A, B or C"]
    P2 --> P3["Phase 3: Validate prices, compute landed cost"]
    P3 --> P4["Phase 4: Compare features for your job"]
    P4 --> P5["Phase 5: Synthesize human reviews"]
    P5 --> P6["Phase 6: Verdict"]
    P6 --> V{"Validation checklist"}
    V -->|a check fails| FIX["Fix it, do not disclaim it"]
    FIX --> V
    V -->|all pass| R["Report"]
```

Quick-pick follows the same path with fewer searches and candidates and a condensed report.

## Phase 0: Intake

Research does not start until five things are known: the category and use, the budget and whether it is hard or soft, must-haves versus nice-to-haves, the market, and the urgency. Questions the conversation has already answered are skipped.

**Why:** the use, not the product name, defines the candidate set, and the market decides the stores, taxes and sale calendar. A wrong assumption about any of these wastes everything that follows.

Then Claude chooses quick-pick or deep-dive and says which. Quick-pick is for low-stakes purchases (the skill gives roughly 300 SAR or 80 USD as the line) or when you say "just tell me". Deep-dive is for high stakes, durable goods, or a buyer who is torn.

## The market profile

Once the market is known, Claude reads the reference file and builds a short profile of that country before researching. The skill contains no list of stores for any country. It contains a method for finding them, so it works the same way in Riyadh, Berlin, São Paulo or Manila.

The profile has five parts:

| Part | What gets identified |
|---|---|
| **Store landscape** | The dominant marketplaces, the authorized big-box and specialist retailers, the brand's own stores, category specialists, and credible cross-border stores. A manufacturer's "where to buy" list for the country, when one exists, settles authenticity questions directly. |
| **Local or global** | The rule for choosing between a local store and an import. See [below](#local-or-global). |
| **Landed-cost inputs** | The VAT or GST rate and whether shown prices include it, the import value below which no duty is collected, typical duty above it, carrier clearance fees, payment surcharges and cash-on-delivery fees. These are looked up, never quoted from memory. |
| **Sale calendar** | The two to four big discount windows of that market, the next one verified by a live search, and whether this category really gets discounted in it. |
| **Local-language reviews** | At least one search in the market's main language for any significant purchase, because English-language sources miss local reality: warranty service, regional firmware, units that differ from the one reviewed abroad. Local sources are weighted by the same tiers as any other; local does not mean credible. |

### Local or global

1. If the local option's total landed cost is within roughly 10–15% of the best import, prefer local. Local warranty service, easier returns and delivery certainty are worth a small premium.
2. Beyond that gap, present both: the saving, and exactly what is given up for it (warranty validity, return friction, waiting time, customs risk).
3. Check whether the imported unit differs from the local one: warranty coverage, plug and voltage, radio bands, region locks, firmware and language. A cheaper unit the local service center refuses to touch is not cheaper.

The percentages are a guide. A hard budget ceiling, or a category where warranty barely matters such as cables, shifts the balance toward price.

## Phase 1: Candidate discovery

Products and stores are treated as two separate problems. Mixing them is how people end up with a great product from a store that never ships it.

**Products.** The search covers the category leaders, the value pick, and at least one challenger that is strong in owner communities but missing from "best of" lists. The shortlist is capped at five. For each candidate the current generation and release date are noted, because recommending a model shortly before its successor launches is a real failure.

**Stores.** For each shortlisted product, every store that stocks it in your market: the brand's store, major marketplaces, specialists, local retailers, and credible imports at landed cost. Price and seller identity are both recorded. "Sold by the marketplace" and "sold by a third-party seller, fulfilled by the marketplace" are different stores with different risk, even on one page.

## Phase 2: Store grading

Each store is graded on five axes:

| Axis | The question |
|---|---|
| Authenticity risk | Official retailer, authorized reseller, or a marketplace seller of unknown provenance? |
| Warranty validity | Does the manufacturer honor the warranty for units bought there, in your country? Gray imports often void it. |
| Returns | The window, restocking fees, and who pays return shipping. |
| Delivery | Realistic speed to your city, not the advertised one. |
| Reputation | Recent buyer complaints and community threads, not the store's own testimonials. |

The result is a tier, not a number:

- **A**: official or authorized, local warranty, clean returns.
- **B**: reputable with one real caveat.
- **C**: meaningful authenticity or service risk. Allowed in the report only with the risk in plain language, and never as the default pick.

**Why tiers:** the skill forbids invented numbers and forbids blending price and quality into one score. A single score would let a low price cancel out a warranty problem without the buyer seeing it. Two columns keep the trade-off visible.

## Phase 3: Price validation

- Every price carries a source link and the date it was fetched.
- Cross-border options are compared at total landed cost: item, shipping, customs, VAT and any payment surcharge.
- Everything is converted to one currency, stated once.
- Where a price tracker exists for the market, price history is checked. "20% off" an inflated list price is not a deal.
- A price that looks too good is treated as a warning about the store, not as a win.

## Phase 4: Feature comparison

Candidates are compared on the dimensions that matter for the job you described, not on the ones manufacturers prefer. Marketing figures such as peak numbers, burst modes and "up to" claims are replaced with sustained real-world figures from testing sources wherever those exist.

Every candidate gets a weaknesses line written with the same care as its strengths. If no weakness was found, the skill treats the research as unfinished.

## Phase 5: Human review synthesis

The skill calls this its core value. Star averages are noise; patterns across independent people are signal.

**Source tiers**

| Tier | Sources | Weight |
|---|---|---|
| 1 | Independent lab or instrumented testing, and long-term reviews ("six months later") | Highest |
| 2 | Experienced individual reviewers doing real hands-on evaluation, in articles or video; owner communities for failure reports and what living with the product is like | Second |
| 3 | Affiliate listicles, spec-sheet rewrites, and any review without a single negative word | Near zero |

For video reviews the transcript is used where the tools allow it. Otherwise the description, pinned comment and top comments are read, since owners' corrections in the comments are often worth more than the video.

**How findings are extracted**

- Failure modes are logged, not adjectives: what broke, degraded or annoyed owners, and after how long.
- A failure mode is **confirmed** only when it appears in three or more independent sources. Below that it is **isolated reports**.
- First impressions are kept apart from long-term ownership, because most reviews are written in the honeymoon period.
- Sponsorship and free-unit disclosures are flagged. A highly specific negative review counts for more than a generic positive one.
- The reviewer–user gap is noted: a flaw reviewers dwell on may be irrelevant to your use, and the reverse. Findings are mapped back to your intake answers.

## Phase 6: Verdict

The report ends with a definite position. The deep-dive template has six sections: candidates at a glance, per-candidate honest read, where to buy each, recommendation with a runner-up and its winning condition, wait or buy now, and confidence with what would change the verdict. Quick-pick reduces this to the glance table, the recommendation, wait-or-buy and one caveat line. The [usage guide](usage.md#reading-the-report) explains how to read each section.

## The validation checklist

Before the report is delivered, Claude runs eight checks. A failed check has to be fixed, not excused with a disclaimer.

1. Every price has a link and a fetch date.
2. Total landed cost is computed for every cross-border option.
3. Every store has an A/B/C grade with the deciding reason.
4. Every candidate has at least one stated weakness.
5. Every "confirmed" failure mode cites three or more independent sources.
6. Each candidate has at least one Tier 1 or Tier 2 source, and no conclusion rests on Tier 3 content.
7. The recommendation traces back to your intake answers.
8. "Don't buy", "keep what you have" and "wait" were weighed against all candidates, and the report says so if one of them wins.

## Boundaries

- No fabricated prices, stores or reviews. An unverifiable fact is reported as unverifiable.
- No affiliate or sponsored links.
- Product research, not financial advice. For large purchases with financing, the numbers are presented and the decision is yours.

## How the skill is packaged

| File | Size | When Claude reads it |
|---|---|---|
| `SKILL.md` header (name and description) | About 760 characters | Always available, so Claude can tell when the skill applies |
| `SKILL.md` body | About 190 lines | When the skill is triggered |
| `references/market-discovery.md` | About 85 lines | Once your market is known |

The Agent Skills format calls this progressive disclosure: the detail is loaded only when it is needed.
