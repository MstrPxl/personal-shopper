# Usage

## Starting an investigation

Ask about a purchase the way you would ask a friend. The skill's description tells Claude to use it whenever you are deciding what to buy or where to buy it, including:

- "Which X should I get?" and "Best X for Y?"
- "Is X worth it?" and "X vs Z?"
- "Where is X cheapest?" and "Find me a deal on X."
- "Should I buy this now or wait?"
- A product link with "what do you think?"

To be certain the skill runs, call it by name: `/personal-shopper`, or `/personal-shopper:personal-shopper` if you installed it as a Claude Code plugin.

It is not meant for selling things, building online shops, or business procurement.

## The opening questions

Before any research the skill has Claude ask up to five short multiple-choice questions. A wrong assumption at this point wastes the whole investigation, so it asks first. It skips any question your message already answered.

| Question | Why it matters | A useful answer |
|---|---|---|
| **Category and use** | The job defines the candidates, not the product name. "Headphones" is too wide; "headphones for a loud train commute and work calls" is a brief. | "A laptop for video editing on location, carried every day." |
| **Budget** | The ceiling, and whether it is hard or soft: whether an option just above it may be considered at all. | "300 USD, hard limit." |
| **Must-haves and nice-to-haves** | A must-have disqualifies a candidate outright. A nice-to-have only adds points. | "Must run two monitors. A card reader would be nice." |
| **Market** | The country you will buy in. Stores, taxes, warranty rules and sale seasons all depend on it. | "Buying in Brazil, delivered to Recife." |
| **Urgency** | Whether you need it now or can wait weeks for a sale or a new model. | "No rush, I can wait for a sale." |

You can answer all five in your first message and go straight to research. See the [example requests](#example-requests).

## Two depth modes

Claude picks a mode after the questions and tells you which one it chose.

| | Quick-pick | Deep-dive |
|---|---|---|
| **Used for** | Low-stakes purchases, roughly under 80 USD, or when you say "just tell me" | Expensive or durable goods, or when you are torn between options |
| **Searches** | 3 to 6 | No fixed number; the full method below |
| **Candidates** | 2 or 3 | 3 to 5 |
| **Report** | Comparison table, recommendation, wait-or-buy, one caveat line | The full report described below |

If it picks the wrong mode, say so: "do a deep-dive" or "quick-pick is enough".

## Reading the report

### Candidates at a glance

One row per candidate. The specs shown are the ones that matter for the use you described, not the full spec sheet. The price is the best **total landed price** found, and it comes with the store and that store's grade.

### Per-candidate honest read

For each candidate: what it does well for your job, where it is weak, and its failure modes. Two labels are worth knowing:

- **Confirmed** means the same failure shows up in at least three independent sources. The report gives the count.
- **Isolated reports** means fewer than three. Take it as a possibility, not a pattern.

Every candidate has at least one weakness listed. A flaw that reviewers care about may not matter for your use, and the reverse; the report maps each finding back to what you said you need.

### Where to buy each

Stores are compared with a grade and a dated, linked price. The grades:

| Grade | Meaning |
|---|---|
| **A** | Official or authorized, with a local warranty and clean returns. |
| **B** | Reputable, but with one real caveat: slow shipping, a restocking fee, or unclear warranty. |
| **C** | Meaningful risk about authenticity or service. It can still appear in the report, with the risk spelled out, but never as the default pick. |

Price and grade are separate columns on purpose. You see the trade-off; nothing is folded into one number.

On a marketplace, "sold by the marketplace" and "sold by a third-party seller" count as different stores with different grades, even on the same product page.

When an import is cheaper, the report compares **total landed cost**: item, shipping, customs, VAT and any payment surcharge, in one currency. If the local option is within roughly 10–15% of the import, the skill prefers local, because local warranty service, returns and delivery certainty are worth a small premium. Beyond that gap it shows both and states what you give up for the saving.

### Recommendation

One pick, with reasoning tied to your answers. Then one runner-up, with the exact condition under which it becomes the better choice ("if you take calls for more than an hour a day, get B instead").

The pick can be "don't buy", "keep what you have" or "wait". The skill checks whether one of those beats every candidate and says so when it does.

### Wait or buy now

Whether a successor is due soon, and when the next sale seasons fall in your country. Recommending a model weeks before its replacement launches is a failure the skill is told to avoid.

### Confidence and what would change my mind

A plain statement of how sure the verdict is, and the specific missing evidence that would flip it. Use this section to decide whether to act now or look further.

## Getting better results

- **Describe the job, not the product.** "A quiet keyboard for a shared office" gets a better shortlist than "a good keyboard".
- **Say whether the budget is hard or soft.** It changes which candidates survive.
- **Name your country, and your city if delivery is uneven where you live.** Delivery is graded on realistic speed to your city.
- **Mention what you own now.** "Keep what you have" is one of the verdicts it weighs.
- **Share a link** if you already have a product or a listing in mind.
- **Keep the conversation going.** After the report you can ask it to add a candidate, re-check a price, or redo the verdict with a different budget.

## What it will not do

- Invent a price, a store or a review. If something cannot be verified, the report says so.
- Use affiliate or sponsored links. It prefers to link the store's own product page.
- Place an order. The skill covers the research; buying is up to you.
- Give financial advice. For a big purchase with financing it presents the numbers and leaves the decision to you.

## Example requests

Short, and the skill asks the rest:

```text
Is the new Kindle worth it if I already have one from 2019?
```

Everything up front, so research starts at once:

```text
/personal-shopper I need a 27-inch monitor for programming and some photo editing.
Budget 400 USD, hard limit. It must have USB-C with 65 W charging; a height-adjustable
stand would be nice. I'm buying in Germany. No rush, I can wait for a sale.
```

A low-stakes purchase:

```text
Just tell me which USB-C charger to get for a laptop and a phone. I'm in Canada.
```

A "where", not a "what":

```text
I've decided on this espresso machine: <link>. Where should I buy it in the UAE,
and is it worth importing?
```

Wait or buy:

```text
Should I buy a mid-range phone now or wait? Mine still works but the battery is dying.
I'm in India and can spend around 30,000 rupees.
```
