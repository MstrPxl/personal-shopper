# Customizing

The skill is two Markdown files. To change how it behaves, edit them and install your edited copy. This page lists what is safe to adjust and where each value lives.

## Before you edit

- Work on a copy you control: fork this repository, or use the [plain-folder install](installation.md#claude-code-plain-folder) and edit the files in `~/.claude/skills/personal-shopper/`.
- A plugin install is replaced on update, and a Claude app install is whatever zip you last uploaded. Edits made anywhere else are lost or never seen.
- Keep `name: personal-shopper` in the header the same as the folder name. The Agent Skills format requires them to match.

## Values you can change

All of these are in [`SKILL.md`](../skills/personal-shopper/SKILL.md) unless marked otherwise.

| What | Where | Shipped value | Why you might change it |
|---|---|---|---|
| Quick-pick threshold | Phase 0, "Quick-pick" | Roughly 300 SAR / 80 USD | Put it in your own currency, or raise it if you want short answers for mid-priced items. |
| Searches in quick-pick | Phase 0, "Quick-pick" | 3–6 | Lower for speed, higher for more certainty. |
| Shortlist size | Phase 1, "Products" | 5 at most | Smaller keeps reports short. |
| Local-preference band | Phase 1, and section 2 of [`market-discovery.md`](../skills/personal-shopper/references/market-discovery.md) | Local preferred within roughly 10–15% of the import's landed cost | Widen it if warranty service matters a lot to you; narrow it if you are comfortable importing. Change both places. |
| Store grading axes | Phase 2 | Authenticity, warranty, returns, delivery, reputation | Add an axis you care about, for example repair availability. |
| Confirmation threshold | Phase 5, and the validation checklist | 3 independent sources | Change both places. Lowering it makes the report more alarmist. |
| Source tiers | Phase 5 | Named examples for Tier 1 and Tier 2 | Add testing sites or communities you trust for the things you buy. |
| Report template | Phase 6 | Six sections | Reorder, rename or drop sections. Keep the confidence section; it is what keeps the verdict honest. |
| Trigger phrases | `description` in the header | A list of English phrasings | Add phrasings in your language. The description must stay within 1024 characters. |

## Adding knowledge about a category

If you often buy in one category, give the skill a reference file for it. For example, `references/laptops.md` with the measurements that matter, the testing sources worth trusting and the known traps.

1. Create the file next to `market-discovery.md`.
2. Add one line to `SKILL.md` saying when to read it, such as: "For laptops, read `references/laptops.md` before Phase 4."

Claude loads a reference file only when the instructions send it there, so extra files cost nothing on unrelated requests. Keep each file focused, and keep `SKILL.md` itself under 500 lines, as the format recommends.

## What to leave alone

These are what make the result trustworthy. Removing them makes the skill more agreeable and less useful.

- "Don't buy" and "buy the cheaper one" as valid verdicts.
- A weakness for every candidate.
- Price and store grade in separate columns, with no combined score.
- A link and a fetch date on every price.
- No fabricated prices, stores or reviews.
- The validation checklist before delivery.

## Checking your change

1. Run `python scripts/package.py --check` from the repository root. It verifies the header, the length limits and the references the instructions point to.
2. Install the edited copy and ask the same purchase question you asked before the change. Compare the two reports.
3. Ask one low-stakes and one high-stakes question, to see that both depth modes still behave.

To share your version, build the upload zip with `python scripts/package.py`. It is written to `dist/personal-shopper.zip`.
