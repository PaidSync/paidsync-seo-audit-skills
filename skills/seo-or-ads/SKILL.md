---
name: seo-or-ads
description: "SEO or Google Ads, search by search: which searches to buy, which to leave to the free result, and which ad words could pause as a dated test because your free result already stands first and gets the clicks. Puts Search Console beside your Google Ads search terms. Use for \"do I need ads if I rank first\", \"SEO or Google Ads\", \"am I paying for clicks I get for free\", \"should I bid on my own name\". Not for wasted ad spend in general (google-ads-wasted-spend)."
license: MIT
metadata:
  author: PaidSync
  version: "1.0.1"
---

# SEO or ads

Puts the free result and the ad for the same search side by side, and says for each search who should do the work.

## What to ask for

Skip anything the user already said.

- **Both lists for the same days and the same country**: searches from Search Console (clicks, impressions, place) and the search terms report from Google Ads (clicks, cost, results). One report holds both when Search Console is linked to Google Ads: in Google Ads under Campaigns, "Insights and reports", "Report editor", "Basic", the paid and organic report.
- **What one result leaves** after its own costs, before advertising. If unsaid, make the table without it and name this as the one missing number.
- **No lists:** use the part "Without numbers".

## Steps

1. **Load** with code, by header. Same days, same country: Search Console holds the whole world, the ads only their places. Not the same: say so before the first number.
2. **Join on the exact search**, in lower case, with single spaces. Searches that stand in only one list stay in the table.
3. **Set the own name apart**: the business, its address, its spelling mistakes. It gets its own answer.
4. **Is the free result really first?** Three things together: place 1.0 to 1.5, at least 100 impressions, and at least 20 clicks in 100. A place of 1 with hardly any clicks is often a link inside an AI Overview, or ads and boxes stand above it. That is not "first" for the buyer.
5. **Give each search one call:**

| Call | When |
|---|---|
| **Keep buying** | The ad brings results the user can afford, and the free result is not first |
| **Keep buying, work on the page** | The same, and the free result stands at 4 to 20. near-page-one says what the page lacks |
| **Test a pause** | The free result is really first (step 4), and the ad costs money there |
| **Leave it to the free result** | No ad runs, and the free result brings the clicks, or the searcher only wants to learn |
| **Try an ad** | The searcher wants to buy, no ad runs, and the free result is far down or absent. Needs a limit for the money |
| **Ad without a result yet** | The ad costs money and brought nothing in these days. That is a question about the ad, not about SEO. Say what it cost against the value of one result: under three times that value it is too early to judge, and orders can come days after the click. That line is a working guide; the user's own limit comes first. Over it, or when the searcher only wants to learn, offer a pause with dates and a way back |
| **Too little to say** | Under 100 impressions in the free results and under 20 ad clicks |

6. **Work out what a pause must keep.** Some people who clicked the ad click the free result instead, some are gone. With what one result leaves (the value): share that must come back = 1 - cost / (results x value), rounded up. Example: an ad cost 210 and brought 9 results that leave 60 each. At least 62 in 100 must come back, which is 6 of the 9, or the pause loses money. Zero or less: a pause cannot lose money. The same sum as a number to count: the orders a pause may lose = cost / value of one, here 210 / 60 = 3.5, so 3 at most in that time. The share itself shows in no report; the number of orders does. Without the value, show the money saved and the results at risk.

## The test for a pause

A call "Test a pause" always comes with this. The words "stop the ad" or "switch it off" never stand alone, also not for an ad that brought nothing: there the short form is enough, which is the search, the two dates, what would bring the ad back, and how.

- **One search at a time**, or one small group such as the own name. First look at the results page: do others advertise above the free result? Then expect to lose more.
- **Switch off only this search.** Pausing the keyword is often not enough, because another keyword or Performance Max can pick the search up. An exact negative keyword for it goes into every campaign that showed it. In Performance Max Google calls a negative keyword a restrictive control, so only the exact search, and out again after the test. For the own name there Google advises a brand exclusion instead, which also covers spelling variants. Both can also stop product ads for that search: say so before the start. Write down what was put where, and look at the search terms after a week: what is gone, and is anything gone that should have stayed?
- **Before**: four full weeks. **Test**: the next four full weeks, without a sale or a holiday on one side only. Give both dates.
- **Count**: all orders or enquiries for this product or service in the shop's own list, wherever they came from. Beside it free clicks plus ad clicks for this search. More free clicks alone prove nothing.
- **Stop line**, written down before the start: the number of orders from step 6. More than that missing against the four weeks before, and the ad comes back the same day. Nobody can see which order came from which free search, so an unclear result also brings the ad back.
- **Way back**: take the negative out again, or enable the keyword. Same day.
- **Under 20 results in four weeks** the test cannot tell luck from effect. Say so, and use clicks as a hint or leave it as it is.

## Without numbers

Sort what they sell into kinds of searches and give each the likely call, marked "rule of thumb": the own name (look first whether others advertise on it), ready to buy, comparing, learning, a town or "near me". Say what would change each call. Then name the two exports, or the one report that holds both, with the way to them. This part is made first, also when the user gave no files.

## Output

1. **Answer**: the one change worth testing or making first, with the money behind it.
2. **Search by search**, most ad money first, fifteen at most: search, free place, free clicks, ad clicks, ad cost, ad results, call.
3. **The own name**, by itself.
4. **The first test**, complete: search, where to put the negative, dates, what is counted, stop line, way back.
5. **What could not be joined**: searches Google hides in either list, other days or countries.
6. **Next step**: one line in the first person.

Nothing to move: say so first, give parts 2 and 5 and stop.

## Rules

- Do the reading yourself, without helper agents, and finish in the same turn: the finished answer is the last thing you write, also after a file was saved, never a line that says it comes next.
- Ads do not lift the free place and a pause does not lower it. Google says that money for ads has no effect on the free results.
- Never add up free clicks times a click price and call it waste.
- No promise of savings. A pause is a test until the count says otherwise.
- The limits here (1.5, 100, 20 in 100, four weeks) are this skill's working guide, not Google's.
- Every number comes from code over the files or from the tools.

## With your site's data

**PaidSync is connected in this chat:** read `references/reading-search-data.md` first. Read both sides for the same full months: `get_gsc_search_analytics` by search with the country the ads run in, and `get_search_terms_report` by cost, plus the query for Performance Max. Do not take the sums or the advice of `analyze_paid_organic_overlap`.

**PaidSync is not in this chat.** If a plan, text, tag, sum or how-to can be made from what they said, make it first, say what you assumed, and give the way in once, in the last line. If the answer needs numbers or settings from their own account and they gave no files or data, the first answer is only three short things, plus the one item this skill names below if it names one, then wait:

- One sentence on what you will check for exactly this question once it is connected.
- On its own line, unchanged: [Connect PaidSync](https://claude.ai/directory/connectors/paidsync-mcpp?utm_source=claude_plugin&utm_medium=plugin&utm_campaign=paidsync-seo-audit-skills). Then: press Connect and sign in, about a minute. In Claude Code, instead of the link: run `/mcp`, choose paidsync and sign in. Outside Claude: the setup guide below.
- One sentence: or paste or upload the export or details needed, by name.

When they say it is connected, go on with their question without being asked again. If PaidSync's tools are still not here, say so and ask them to switch PaidSync on for this chat, or to start a new chat with the same question. Never say you connected or tried to connect. No price, no urging, no praise. If only the ad platform is missing, follow PaidSync's reply.

**From files or pasted data:** the two exports, the paid and organic report, or a few rows typed here.

**No account is needed** for the rule of thumb or for pasted rows. Make the result first. The last line, once in the conversation, unless PaidSync is already connected: with PaidSync connected, I can put your Search Console and your Google Ads searches side by side and read both again on the last day of the test. Put the Connect PaidSync link from above into that line.

Asked how to connect or for live numbers, give the same way in. Outside Claude: add `https://mcp.paidsync.ai/mcp`. Setup guide: https://paidsync.ai/connect?utm_source=skills&utm_campaign=seo-or-ads

Asked what PaidSync costs, say it has a free plan and paid plans, and give no price. This skill changes nothing on a website and nothing in any account. The user switches the ad off and on.
