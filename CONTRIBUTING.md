# Contributing

Issues and pull requests are welcome.

## Reporting a bad result

This is the most useful thing you can send. Open an issue with:

- the request you made and your answers to the opening questions, with anything private removed
- what the skill concluded
- what was wrong: a store it should not have trusted, a known fault it missed, a stale or wrong price, a model about to be replaced
- which Claude product you used, and whether web search was on

One concrete failure is worth more than a general suggestion, because it shows which rule did not hold.

## Proposing a change to the skill

The skill is meant to stay short and to work in any country. Before opening a pull request, check your change against these:

- **Global, not local.** Do not add store names, tax rates or sale dates for one country to `SKILL.md`. The skill discovers those per market. A rule that helps in every market belongs; a list for one market does not.
- **A rule comes with its reason.** The existing instructions explain why each rule exists. Keep that style.
- **Short.** `SKILL.md` stays under 500 lines. Detail goes in a file under `references/`, with one line in `SKILL.md` saying when to read it.
- **No softening.** Changes that make the verdict more agreeable are not accepted: dropping the weaknesses line, blending price and store grade, or lowering the evidence bar without a reason.

Then:

1. Edit the files under `skills/personal-shopper/`.
2. Bump `metadata.version` in the `SKILL.md` header and add a matching `## vX.Y.Z — YYYY-MM-DD` entry to `CHANGELOG.md`.
3. Run `python scripts/package.py --check`.
4. Try the change on a real purchase question, and say in the pull request what you asked and what changed in the answer.

## Documentation changes

The pages in `docs/` describe what `SKILL.md` says. If you change the skill, update the page that describes that part. If a page and the skill disagree, the skill is right and the page has a bug.

## For maintainers: releasing

1. Confirm `python scripts/package.py` passes. It writes `dist/personal-shopper.zip`.
2. Commit, then tag the commit `vX.Y.Z` and push the tag.
3. Create a GitHub release for the tag and attach `dist/personal-shopper.zip` under exactly that file name. The download link in the README points to `releases/latest/download/personal-shopper.zip`.

The plugin entry in `.claude-plugin/marketplace.json` has no `version` field on purpose. Without one, Claude Code users who update the plugin follow this repository's commits, so there is no second version number to forget.
