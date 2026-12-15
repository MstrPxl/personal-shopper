# FAQ

## Using it

**Does it work outside the United States?**
Yes. The skill has no built-in store list for any country. Once it knows where you are buying, it builds a market profile for that country: the marketplaces, the authorized retailers, tax and import basics, the sale calendar, and reviews in the local language. See [the market profile](how-it-works.md#the-market-profile).

**Why does it ask questions before it starts?**
Because the answers decide the result. The use defines which products are candidates, and the country decides which stores, taxes and warranties apply. It skips anything you have already said, so you can avoid the questions by putting use, budget, must-haves, country and urgency in your first message.

**Can I make it shorter, or more thorough?**
Yes. Say "just tell me" or "quick-pick" for the short version, and "do a deep-dive" for the full one. Otherwise it chooses by the stakes and tells you which mode it picked.

**It answered without using the skill. What now?**
Call it by name: `/personal-shopper`, or `/personal-shopper:personal-shopper` when installed as a Claude Code plugin. Also check that the skill is switched on and that web search is available in the conversation.

**Can it buy the item for me?**
No. The skill covers the research and ends with a recommendation. You place the order.

**Does it handle second-hand or used items?**
It has no specific rules for them. The store grading assumes retailers with warranty and return policies, which private sellers do not have. You can still ask, but read the result with that in mind.

## Trusting it

**Does it earn anything from the links?**
No. The skill forbids affiliate and sponsored links and prefers the store's own product page.

**How do I know a price is real?**
Every price in the report has a source link and the date it was fetched. Open the link. If a price cannot be verified, the skill requires the report to say so, not to fill the gap.

**The price I see in the store is different.**
Prices change within days, and sometimes by region or account. The fetch date tells you how old the figure is. Ask Claude to re-check it, or go by the store page.

**Why is there no overall score out of 10?**
A single score would hide the trade-off you most need to see. A low price would quietly cancel out a missing warranty. The skill keeps price and store grade in separate columns, and it grades stores A, B or C instead of inventing numbers.

**Why three sources before a fault counts as "confirmed"?**
One angry review is an anecdote. The same specific failure described by three independent sources is a pattern. Below three, the report still mentions it, as "isolated reports".

**Why does it ignore "best of" lists?**
Lists built on affiliate links are paid when you click, and many are rewritten spec sheets. The skill gives them near-zero weight and requires at least one stronger source per candidate: measured testing, a long-term review, a hands-on reviewer or an owner community.

**Why did it tell me not to buy anything?**
Before delivering, it checks whether "don't buy", "keep what you have" or "wait" beats every candidate. If one does, that is the verdict.

**Can it be wrong?**
Yes. It reads public pages and reports what they say. Reviews can be thin for new products, a store's stock can differ from its listing, and a grade is a judgment from public evidence. The last section of every report states the confidence and what would change the verdict. Treat that section as part of the answer.

## Limits

**What does it need to run?**
A Claude product that supports skills, with web search available. Without web access there is nothing for it to verify.

**Does it watch videos?**
It reads them. Where the tools provide a transcript, it uses that. Otherwise it reads the description, the pinned comment and the top comments.

**Does it track prices over time or alert me?**
No. It checks price history at the moment you ask, where a tracker exists for your market. It does not monitor anything afterwards.

**What can't it see?**
Prices shown only to logged-in members, stock in a physical shop, and whether a particular unit is genuine. It can tell you which sellers carry more risk; it cannot inspect the box.

**Is this financial advice?**
No. It is product research. For large purchases with financing it presents the numbers and leaves the decision to you.

**What is it not for?**
Selling, e-commerce development and business procurement. The skill's description excludes them.

## The project

**Can I change how it behaves?**
Yes. See [Customizing](customizing.md).

**How do I report a bad result?**
Open an issue with the request you made, what it concluded and what was wrong. See [CONTRIBUTING.md](../CONTRIBUTING.md).

**What license is it under?**
[MIT](../LICENSE).
