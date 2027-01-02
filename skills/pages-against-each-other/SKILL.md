---
name: pages-against-each-other
description: "Two of your own pages shown for one Google search (keyword cannibalization): says whether it hurts at all, which page should stay, and what to do with the other: merge and redirect, give it a new job, or leave it. From a Search Console export, live, or by reading the pages. Use for \"my pages compete with each other\", \"which of these two pages should rank\", \"do I have keyword cannibalization\", \"should I merge these pages\". Not for pages missing from Google (search-console-indexing-check)."
license: MIT
metadata:
  author: PaidSync
  version: "1.0.1"
---

# Pages against each other

Often two pages for one search are no problem, sometimes they even hold two places. This tells the real cases from the harmless ones before anybody deletes a page.

## What to ask for

Skip anything the user already said.

- **The search and its pages** from Search Console: impressions, clicks and place of each page, and the numbers of the search itself. By day is best.
- **Or the pages alone**: addresses, or a site. Then do the reading part below.
- **Which page sells or brings enquiries**, if they know.

## Steps

1. **Load** with code, by header. Set the business's own name apart. Keep searches where at least two own pages have 50 impressions or more and the smaller one has a tenth of the bigger one.
2. **Are they shown together or in turns?** In a list by search, two own pages in one result count once. In a list by page each counts. So:
   - overlap = (impressions of the two pages added, minus impressions of the search) / impressions of the smaller page
   - **0.7 or more: together.** Both stand in the same results. The site holds two places.
   - **0.3 or less: in turns.** Google shows one or the other.
   - Between: partly. Look at the days. No number of the search itself: say that this cannot be told.
   Use this only when two pages make up the search, for the same country, device and days on both sides. With a third page of some size the sum says nothing about a pair: look at the days, page by page, or say that it cannot be told.
3. **Leave these alone:**
   - searches for the own name
   - pages shown together that both get clicks
   - pages for different wishes, such as a guide and a product page, when each gets clicks
   - language or country versions of one page. They need their own marking (hreflang), not a merge
   - a case where one page already has nine of ten clicks
4. **These are real**: two pages for the same wish, shown in turns, neither of them in the first places; or an old page (last year's offer, a discontinued product) standing where the page that sells should stand.
5. **Choose the page that stays.** Open them. In this order: it gives the searcher what they want; it leads to the sale; it has the clicks; other sites and own pages link to it; its address will still be right next year.
6. **Say what happens to the other one:**

| The other page | What to do |
|---|---|
| Same job, nobody needs it | Move its good parts over, then a permanent redirect (301 or 308) to the page that stays. Change own links and the sitemap. Google says to keep such a redirect for at least one year |
| Another job, badly told | New title, heading and first lines for its own search, and a link to the page that stays |
| A near copy that must exist, such as a print or filter version | Name the page that stays as its main address (canonical). Google takes it as a strong hint, not an order |

7. **Before any redirect** check what else leads to the old address: ads, emails, a QR code. Keep a copy of its text.

Do not use robots.txt, noindex or the removal tool to make Google choose between two own pages. Google advises against all three for this.

## Without numbers

Pages named or a site opened: read titles, main headings and first lines of the pages, five at most, and list pairs that answer the same question for the same buyer. Call them "same job, by reading", say which page should stay and why. Then the check that settles it: in Search Console, Performance, click the search, then Pages. Two pages with many impressions each: bring these numbers back here. Write no finding about rankings before that.

**Only described in words**, such as "two pages about dog grooming": that is enough for a first result. Give this test for their two pages, filled in with their subject, before anything about connecting. Say with it that nothing is redirected before both pages, their clicks and the ads and links that lead to them were looked at:

| Your two pages | What usually fits |
|---|---|
| Same buyer, same question, nearly the same words | One is enough. Keep the one that leads to the sale, move the good parts over, redirect the other |
| One sells, one explains | Keep both. Say so in title and heading, and link the explaining one to the selling one |
| Two places, two sizes, two services, each with facts of its own | Keep both, and let the title name the difference |
| One is out of date | Move what is still true, redirect the old one |

## Output

1. **Answer**: how many real cases, and the first one in a sentence. "Nothing is wrong" is a full answer.
2. **The real cases**: search, pages with impressions, clicks and place, together or in turns, which stays and why, what happens to the other.
3. **For the first case, ready to use**: what to move over, old address to new address, the links to change, or the new title and heading for the page with another job.
4. **Looks like a case and is none**: search and the reason.
5. **How to test it**: one case at a time. Write down the day. After four to six weeks compare the clicks of both pages together with the same number of days before. Only the page that stays going up proves nothing.
6. **Way back**: the saved text, and the redirect taken out. Say that Google needs weeks for both directions.
7. **Next step**: one line in the first person.

## Rules

- Do the reading yourself, without helper agents, and finish in the same turn: the finished answer is the last thing you write, also after a file was saved, never a line that says it comes next.
- Two pages for one search are not a penalty and not an error. Google's guides describe copies as normal.
- Never advise deleting a page that has clicks without a redirect.
- No promise that a merge brings more clicks.
- The limits here (50 impressions, 0.7 and 0.3, nine of ten) are this skill's working guide, not Google's.
- Every number comes from code over the file or from the tool.

## With your site's data

**PaidSync is connected in this chat:** read `references/reading-search-data.md` first. Read three months by search and page together, sorted by impressions, final days only, and the same days by search alone for the impressions of the search itself. For the first cases read `["date","page"]` with `filter_query`, which also matches longer searches: check that the sum fits. `inspect_gsc_url` shows whether Google already treats one page as a copy of the other.

**PaidSync is not in this chat.** If a plan, text, tag, sum or how-to can be made from what they said, make it first, say what you assumed, and give the way in once, in the last line. If the answer needs numbers or settings from their own account and they gave no files or data, the first answer is only three short things, plus the one item this skill names below if it names one, then wait:

- One sentence on what you will check for exactly this question once it is connected.
- On its own line, unchanged: [Connect PaidSync](https://claude.ai/directory/connectors/paidsync-mcpp?utm_source=claude_plugin&utm_medium=plugin&utm_campaign=paidsync-seo-audit-skills). Then: press Connect and sign in, about a minute. In Claude Code, instead of the link: run `/mcp`, choose paidsync and sign in. Outside Claude: the setup guide below.
- One sentence: or paste or upload the export or details needed, by name.

When they say it is connected, go on with their question without being asked again. If PaidSync's tools are still not here, say so and ask them to switch PaidSync on for this chat, or to start a new chat with the same question. Never say you connected or tried to connect. No price, no urging, no praise. If only the ad platform is missing, follow PaidSync's reply.

The one item this skill adds to those three: how to see it alone. In Search Console open Performance, Search results, click the search, then Pages. One page with nearly all clicks: nothing to do. Two with many impressions each: paste both rows and the total above them.

**From files or pasted data:** the rows of one search by page with its total, or an export by search and page.

**No account is needed** when there are rows to paste or pages to read. Make the result first. The last line, once in the conversation, unless PaidSync is already connected: with PaidSync connected, I can go through all searches of your site at once and see day by day which page Google shows. Put the Connect PaidSync link from above into that line.

Asked how to connect or for live numbers, give the same way in. Outside Claude: add `https://mcp.paidsync.ai/mcp`. Setup guide: https://paidsync.ai/connect?utm_source=skills&utm_campaign=pages-against-each-other

Asked what PaidSync costs, say it has a free plan and paid plans, and give no price. This skill changes nothing on a website and nothing in any account.
