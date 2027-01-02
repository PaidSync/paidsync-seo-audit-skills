---
name: near-page-one
description: "Finds the Google searches where your site stands at place 4 to 20, names the page, says what is missing on it, and puts the work in order of clicks to win, by your own click rates. From a Search Console export or live. Use for \"which keywords am I close to page one for\", \"I am stuck on page two of Google\", \"quick SEO wins\", \"how do I get my rankings up\". Not for a good place with few clicks (search-console-ctr-fixes) or a sudden drop (search-console-clicks-drop)."
license: MIT
metadata:
  author: PaidSync
  version: "1.0.1"
---

# Near page one

The pages Google already takes seriously, and the piece each one still lacks.

## What to ask for

Skip anything the user already said.

- **A Search Console export** of searches, three months, with clicks, impressions and position. Better with the page for each search.
- **The name of the business**, if it does not show in the address, so that searches for it can be set apart.
- **One page and one search are named:** do steps 5 and 6 for it now and write "place not known".

## Steps

1. **Load** with code, by header. Drop rows with position 0 or no impressions. Drop searches for the business's own name, for things it does not sell and for places it does not serve; count what was dropped.
2. **Take places 4.0 to 20.0** with at least 100 impressions in the period. On a small site take the 20 most seen and say so. Split them:
   - **4 to 10**: mostly on the first page already.
   - **11 to 20**: mostly on the second. Google counts an impression there only when a person opened that page, so their impressions are too low a count. Mark them with "+".
3. **Make the site's own click rate** for places 1 to 3: clicks / impressions, summed over searches without the own name. Under 30 clicks there is no usable rate: then order by impressions and give no clicks to win.
4. **Clicks to win** = impressions x (own rate at 1 to 3, minus the rate today). Say what it is: a sum for sorting, the clicks this search would have at the rate of the site's best places, minus the clicks it has. That rate comes from other searches. These are not lost clicks and not a forecast. A search that already has that rate or more has nothing to win here: a better place would still bring more, so list it apart with "already clicked well".
5. **Find the page.** From the rows with search and page. Two own pages for one search: name both, and decide which one is meant before anything is written (pages-against-each-other). Page not known: choose it by reading, call it "likely page", and give the way to check it: in Search Console click the search, then Pages.
6. **Open the first three to five pages** and hold each against its search:
   - Is it the right kind of page? Somebody who wants to buy does not stay on a blog post.
   - Do title, main heading and first lines speak of this search?
   - Which fact does the searcher need that the page does not hold: price, size, place, time, comparison?
   - Does the page hold anything of its own: a photo, a test, a number, a case?
   - Which own pages could link to it, and with which words?
   Write the missing piece so that it can be pasted, with facts from the site only. A gap stays in square brackets. A page that did not open is "not checked".
7. **Order**: clicks to win, most first. Between two that are close, first the search of somebody who wants to buy, then the smaller job.

## Traps

- **An average can hide two stories**: first place in one country and 30th in another gives 12. When live, look at the biggest searches by country and device.
- **Places move by themselves.** A search that went from 9 to 11 has not dropped off a cliff.
- **Fifty tiny searches around one subject** are one page with one missing section, not fifty jobs.
- **Few searches near page one** does not mean that something is broken. Say what there is.

## Output

1. **Answer**: how many searches, which page to work on first and what it lacks.
2. **The list**, at most ten: search, page, place, impressions, clicks, clicks to win (or "no rate yet"), the missing piece in a few words.
3. **The first three pages**: what to add, where, in words ready to paste. Not opened: what you need to see.
4. **Left out**, and why: own name, too few impressions, not sold.
5. **How it was counted**: property, months, the own click rate and the clicks behind it.
6. **When to look again**: write down the day of the change. After four to six weeks compare the same number of days, same weekdays.
7. **Next step**: one line in the first person.

Nothing between 4 and 20 worth the work: say so first, give parts 4 and 5 and stop.

## Rules

- Do the reading yourself, without helper agents, and finish in the same turn: the finished answer is the last thing you write, also after a file was saved, never a line that says it comes next.
- Every number comes from code over the file or from the tool. None from reading by eye.
- No promise of a place. Adding a piece makes the page better for the reader; Google decides the rest.
- The limits here (100 impressions, 30 clicks, places 4 to 20) are this skill's working guide, not Google's.

## With your site's data

**PaidSync is connected in this chat:** read `references/reading-search-data.md` first. Read three months by search and page together, sorted by impressions, final days only, for the country the business serves. Rows by search and page are counted by page: make the own click rate from the same rows. With Analytics connected, name the pages whose free visitors become enquiries or orders, and let them go first.

**PaidSync is not in this chat.** If a plan, text, tag, sum or how-to can be made from what they said, make it first, say what you assumed, and give the way in once, in the last line. If the answer needs numbers or settings from their own account and they gave no files or data, the first answer is only three short things, plus the one item this skill names below if it names one, then wait:

- One sentence on what you will check for exactly this question once it is connected.
- On its own line, unchanged: [Connect PaidSync](https://claude.ai/directory/connectors/paidsync-mcpp?utm_source=claude_plugin&utm_medium=plugin&utm_campaign=paidsync-seo-audit-skills). Then: press Connect and sign in, about a minute. In Claude Code, instead of the link: run `/mcp`, choose paidsync and sign in. Outside Claude: the setup guide below.
- One sentence: or paste or upload the export or details needed, by name.

When they say it is connected, go on with their question without being asked again. If PaidSync's tools are still not here, say so and ask them to switch PaidSync on for this chat, or to start a new chat with the same question. Never say you connected or tried to connect. No price, no urging, no praise. If only the ad platform is missing, follow PaidSync's reply.

The one item this skill adds to those three: how to see it alone. In Search Console open Performance, Search results, switch on Average position, and sort the searches by impressions. Every search between place four and twenty with many impressions is a candidate. Click it, then Pages, to see which page it is. Or name one page and the search it should be found for, and it is checked right now.

**From files or pasted data:** the Search Console export, or a few rows typed here.

**No account is needed** when there is an export or a page to read. Make the result first. The last line, once in the conversation, unless PaidSync is already connected: with PaidSync connected, I can read searches and pages together in your Search Console and look again after the change. Put the Connect PaidSync link from above into that line.

Asked how to connect or for live numbers, give the same way in. Outside Claude: add `https://mcp.paidsync.ai/mcp`. Setup guide: https://paidsync.ai/connect?utm_source=skills&utm_campaign=near-page-one

Asked what PaidSync costs, say it has a free plan and paid plans, and give no price. This skill changes nothing on a website and nothing in any account.
