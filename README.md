# SEO Audit and Keyword Research Skills by PaidSync.ai: SEO skills for Claude

Seven skills for somebody who wants more visitors from Google and who also pays, or thinks about paying, for ads. Name a page and get the one thing to fix first. Turn what you sell into the pages worth having. See which searches stand just short of the first page, which of your pages get in each other's way, and where the free result can do the work of an ad.

They work on a page you name, on text you paste, on an export, or live on your own Search Console, Analytics and Keyword Planner through the PaidSync connector this plugin brings. They work in claude.ai, Claude Code, Codex, Cursor and any agent that reads `SKILL.md` files.

PaidSync.ai is independent and is not made, sponsored or endorsed by Google, OpenAI or Anthropic. Google, Google Ads, Google Analytics and Google Search Console are trademarks of Google LLC. ChatGPT is a trademark of OpenAI. Claude is a trademark of Anthropic.

## What the connector in this plugin can do in your name

This plugin brings one connector, PaidSync (`https://mcp.paidsync.ai/mcp`). Once you have signed in, it works on the ad, analytics, tag and shopping accounts you connect to PaidSync. It reads reports. It also has tools that act in your name. They can:

- **Publish:** create campaigns, ads, audiences and lead forms, switch campaigns and ads on, publish a Google Tag Manager version, and change the products, shipping settings and return policies that shoppers see.
- **Delete:** remove or delete campaigns, ads, keywords, audiences, conversion actions, Tag Manager tags, Merchant Center products and more.
- **Send:** upload customer lists, offline conversions, images and videos to the ad platforms, download Meta leads with names, emails and phone numbers when you ask, send a Meta test lead or an appeal to Microsoft for a refused ad, and send PaidSync a problem report if you say yes to it.
- **Change what you spend:** change budgets, bids, bid targets and the spending limit of an account, pause campaigns and switch them on. Meta rules and Google auto-apply, once you turn them on, make later changes by themselves. No tool pays anyone or charges a card.
- **Change access:** invite a person by email to your Meta Business or remove a person or partner from it, create a Google Ads account, link or unlink accounts of yours, and create keys that let your own server send data to Google Analytics or Microsoft Advertising.

Claude is told to change something only when you ask for it. That is an instruction to Claude, not a lock. The full list, and what is asked before a change, is in [CONNECTOR.md](CONNECTOR.md).

## Install

As a Claude Code plugin:

```
/plugin marketplace add PaidSync/paidsync-seo-audit-skills
/plugin install paidsync-seo-audit-skills@paidsync-seo-audit-skills
```

With the skills CLI, from the folder you work in:

```bash
npx skills add PaidSync/paidsync-seo-audit-skills
```

- **claude.ai**: install the plugin from the directory, or zip one folder from `skills/` and upload it in Customize > Skills. Code execution must be on in Settings > Capabilities.
- **By hand**: copy a folder from `skills/` into `.claude/skills/` (Claude Code) or `.agents/skills/` (Codex, Cursor).

Then ask in plain words, for example "Check my website" or "What do people search for when they want what I sell?".

## The skills

| Skill | Ask | What you get |
|---|---|---|
| [`website-seo-audit`](skills/website-seo-audit/SKILL.md) | "Check my website" | The one thing to fix first, at most nine more, and the new title, description and heading ready to paste |
| [`keyword-research`](skills/keyword-research/SKILL.md) | "What do people search for?" | Groups of searches, one page for each, and which page to make first. Measured with Keyword Planner numbers, or marked as not measured |
| [`near-page-one`](skills/near-page-one/SKILL.md) | "Which keywords am I close to page one for?" | Searches at place 4 to 20, the page behind each, what it lacks, in order of clicks to win |
| [`pages-against-each-other`](skills/pages-against-each-other/SKILL.md) | "Do my pages compete with each other?" | The real cases apart from the harmless ones, which page stays, and what happens to the other |
| [`page-brief`](skills/page-brief/SKILL.md) | "Write a content brief for this page" | First lines, headings, facts and their state, what only you can add, links, title and description |
| [`seo-or-ads`](skills/seo-or-ads/SKILL.md) | "Do I need ads if I rank first?" | Search by search: buy, leave to the free result, or test a pause, with dates, a stop line and the way back |
| [`ai-answers-check`](skills/ai-answers-check/SKILL.md) | "Does ChatGPT see my website?" | Which AI robots your robots.txt lets in, what keeps your text out, and new first lines that can be quoted |

If an agent picks the wrong one, name the skill in your question.

## Which plugin for what

- **Clicks dropped, a good place with few clicks, pages missing from Google, sitemap errors:** [Google Search Console by PaidSync.ai](https://github.com/PaidSync/paidsync-ads-skills/tree/main/plugins/google-search-console).
- **Keywords, bids and budgets for ads:** Google Ads and PPC Audit Skills by PaidSync.ai.
- **Does a landing page keep what the ad promised:** Ad Copy Review and Landing Page Audit by PaidSync.ai.

## How the skills judge

- Google's own pages are the yardstick. They were read on 1 January 2027.
- A finding holds the words from your page that show it. What could not be seen is "not seen", never "missing".
- No marks and no health score. Google publishes none.
- No promise of a place, of visitors or of a mention. Google says that nobody can guarantee a first place.
- No number of searches, no click price and no difficulty that did not come from a file or a tool.
- An ad is never just switched off. A pause has two dates, a stop line and a way back.
- The length of a page and a missing llms.txt file are not findings, because Google says neither matters for its results. A text that repeats the same words until it is tiring to read is one: Google's spam policies name it.
- The limits the skills use (100 impressions, places 4 to 20, four weeks) are working guides, not Google's rules. Yours come first.

## What is read, and what is not

- **Pages and robots.txt:** opened by Claude in your chat when it can, about five pages for one answer. PaidSync has no tool for that. When a chat cannot open them, paste the text.
- **Read live, when you connect them:** searches, pages, places and clicks from Search Console, also for Google's AI answers; whether Google has a page; searches a month and click prices from Keyword Planner; the searches your ads were shown for; visits and results from Analytics.
- **Not read:** who links to you, how fast a page loads, what other sites earn, and how often an AI assistant names you.
- **Nothing is changed on your website.** You or whoever looks after it puts the new words in.

## Do it live with PaidSync (optional)

Every skill here works from a page, a text or an export. With the connector, the numbers are read for you from your own Search Console, Analytics and Google Ads. The skills change nothing on a website and change nothing in any ad account.

PaidSync has a free plan and paid plans. Reading an account uses a part of what your plan includes.

- **Claude (web, desktop or mobile):** open [Connect PaidSync](https://claude.ai/directory/connectors/paidsync-mcpp?utm_source=claude_plugin&utm_medium=plugin&utm_campaign=paidsync-seo-audit-skills), press Connect and sign in, then connect Search Console, Analytics or Google Ads.
- **ChatGPT:** open Plugins in the sidebar and search PaidSync.
- **Claude Code with this plugin:** run `/mcp`, choose paidsync and sign in.
- **Claude Code without it, Codex, Cursor or any MCP client:** add `https://mcp.paidsync.ai/mcp`, for example `claude mcp add --transport http paidsync https://mcp.paidsync.ai/mcp`.
- **Setup guide for every assistant:** [paidsync.ai/connect](https://paidsync.ai/connect?utm_source=skills&utm_campaign=readme)

The connect link carries the plugin's name, so the page it opens can tell where the visit came from.

On a Team or Enterprise plan, an owner of your Claude organisation adds PaidSync first.

**PaidSync mentions in answers.** This plugin is made by PaidSync. A skill first makes what it can from the page, the text or the words you gave, and names PaidSync once, in the last line, with the connect link. When the answer needs your own search numbers, you gave no files and PaidSync is not connected, it answers in three short parts instead: what it would check, the link to connect PaidSync, and what you can paste or look up yourself. A skill also names PaidSync when you ask how to connect, and when PaidSync's own reply has to be passed on. Skills never quote a price.

## Privacy and help

- **Without the connector** the skills work in your chat and send nothing to PaidSync. A page you name is opened by Claude, and two skills look at search results with Claude's own web search when your chat has it.
- **With the connector** the reports you ask for are read through your PaidSync account: [privacy policy](https://paidsync.ai/privacy), [terms](https://paidsync.ai/terms).
- **Something is wrong or unclear:** open an [issue](https://github.com/PaidSync/paidsync-seo-audit-skills/issues) without account numbers in it, or write to support@paidsync.ai.

## Related

- [Google Ads and Meta Ads Skills by PaidSync.ai](https://github.com/PaidSync/paidsync-ads-skills): wasted spend, audits and new ads from what your accounts show.
- [Conversion Tracking Skills by PaidSync.ai](https://github.com/PaidSync/paidsync-conversion-tracking-skills): whether the enquiries and orders you steer by are counted right.

## Contributing

Issues and pull requests are welcome. Keep each skill to one job, and try it on made-up numbers before you open a pull request.

## Licence

MIT. See [LICENSE](LICENSE).
