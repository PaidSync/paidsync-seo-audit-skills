# Facts and where they were read

Every rule, limit and menu name of Google, OpenAI and Anthropic used in the skills was read on 1 January 2027 on the page named here. Where a page shows its own date, it is given. Read the page again before changing a skill.

## Google Search

| Fact | Page |
|---|---|
| No one can guarantee a first place. Third-party tools have no access to Google's ranking data. Advertising has no effect on the free results | developers.google.com/search/docs/fundamentals/do-i-need-seo (5 June 2026) |
| Changes show after hours to several months; wait a few weeks; not every change shows | developers.google.com/search/docs/fundamentals/seo-starter-guide (1 December 2026) |
| The length of the content alone does not matter for ranking; repeating the same words over and over is tiring for readers, and keyword stuffing is against the spam policies | the same page, read again 1 January 2027 |
| Not worth the worry: keywords meta tag, words in domain or address, number of words, number and order of headings, the same text at two addresses as a "penalty", E-E-A-T as a ranking factor | the same page, "Things we believe you shouldn't focus on" |
| A page is found without the exact words of the search | the same page, and developers.google.com/search/docs/fundamentals/ai-optimization-guide |
| To be in the results at all: Googlebot not blocked, the page answers with 200, readable content. Even then not guaranteed | developers.google.com/search/docs/essentials/technical (18 December 2025) |
| Titles: descriptive, short, no "Home", none for several pages, no old year, language of the page, one clear main heading. No limit of length; cut to the width of the device | developers.google.com/search/docs/appearance/title-link (10 December 2025) |
| Descriptions: one for each page, facts such as the price are welcome. No limit of length; cut as needed. The snippet comes mostly from the page itself | developers.google.com/search/docs/appearance/snippet (20 April 2026) |
| Google follows links made as `<a href>`; the words of a link tell people and Google what stands behind it | developers.google.com/search/docs/crawling-indexing/links-crawlable |
| Original work, real experience, clear sources, who wrote it. Warning signs: mainly summing up others, a word count, a new date without a real change | developers.google.com/search/docs/fundamentals/creating-helpful-content (5 October 2026) |
| Many pages made mainly for rankings are abuse. So are near-equal pages for regions or towns that lead to one page | developers.google.com/search/docs/essentials/spam-policies (23 November 2026) |
| To say which address counts: redirect and canonical are strong signals, the sitemap a weak one. Not robots.txt, not the removal tool; noindex is not recommended for it. A canonical is a hint, not a rule. Copies are normal | developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls and .../canonicalization (20 August 2026) |
| Permanent redirects are 301 and 308 | developers.google.com/search/docs/crawling-indexing/301-redirects |
| Keep redirects as long as possible, generally at least one year (said for site moves) | developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes |
| Language and country versions are marked with hreflang | developers.google.com/search/docs/specialty/international/localized-versions |
| FAQ results are no longer shown since 7 May 2026 | developers.google.com/search/updates, entries of May and June 2026 |
| Product data makes a page eligible for price and stock in the results; it must describe what stands on the page and be up to date | developers.google.com/search/docs/appearance/structured-data/merchant-listing and .../sd-policies |
| Speed and steadiness: Core Web Vitals report in Search Console, PageSpeed Insights | developers.google.com/search/docs/appearance/core-web-vitals and developers.google.com/speed/docs/insights/v5/about |
| Not all robots can run scripts | developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics |

## robots.txt and AI

| Fact | Page |
|---|---|
| One group per robot, the closest name wins, groups with the same name are added, named groups and `*` are not. The longest path wins, with a tie the less strict rule. A 4xx means no limits. Paths are case-sensitive, an empty Disallow is ignored | developers.google.com/crawling/docs/robots-txt/robots-txt-spec |
| A page blocked in robots.txt can still appear; noindex needs a page Google may read | developers.google.com/search/docs/essentials/technical and .../robots-meta-tag |
| nosnippet keeps a page's text out of AI Overviews and AI Mode; max-snippet:0 is the same; data-nosnippet for parts | developers.google.com/search/docs/crawling-indexing/robots-meta-tag |
| To be quoted in AI Overviews or AI Mode a page must be indexed and allowed a snippet, and the site must be included in Search Console | developers.google.com/search/docs/fundamentals/ai-optimization-guide (2 December 2026) |
| Not needed for Google: llms.txt, cutting text into pieces, writing for AI, special markup, paid mentions | the same page, "Mythbusting" |
| The switch: Search Console, Settings, "Search generative AI"; "Include" is the default | support.google.com/webmasters/answer/16908024 |
| Google-Extended limits training and grounding outside Search; no effect on ranking or on being in Search | developers.google.com/search/docs/fundamentals/gen-ai-controls (24 November 2026) |
| The report "Generative AI performance": clicks and impressions in AI Overviews and AI Mode by page, country, device, date | support.google.com/webmasters/answer/16984139 |
| The same through the API from 18 May 2026, without searches and position | developers.google.com/search/blog/2026/12/search-console-api-ai-platforms (9 December 2026) |
| OAI-SearchBot, ChatGPT-User, GPTBot: what each is for. Blocked from OAI-SearchBot means not shown in ChatGPT's search answers, though possibly as a plain link. Rules may not apply to ChatGPT-User. Let the published addresses through | developers.openai.com/api/docs/bots |
| A place in ChatGPT search is not guaranteed | help.openai.com/en/articles/9237897 |
| ClaudeBot, Claude-User, Claude-SearchBot: what each is for and what a block does | support.claude.com/en/articles/8896518 |

## Search Console, Google Ads, Analytics

| Fact | Page |
|---|---|
| Impression, average position as the topmost place, ads have no position, an AI Overview is one place for all its links, a result on a page nobody opened is not counted | support.google.com/webmasters/answer/7042828 |
| By search: one site counts once. By page: each page counts | support.google.com/webmasters/answer/17011364 |
| To see the pages for a search: click the search, then Pages | support.google.com/webmasters/answer/17010961 |
| 1,000 rows in the table, rare searches left out, numbers usually after 2 to 3 days | support.google.com/webmasters/answer/17010575 |
| A dash in the report is 0 in the export | support.google.com/webmasters/answer/17011364 |
| The filter for the own name is not there for small sites | support.google.com/webmasters/answer/17011259 |
| Keyword Planner: average searches a month for the keyword and close variants, 12 months, rounded; competition counts advertisers; top of page bids are about the 20th and 80th percentile | support.google.com/google-ads/answer/3022575 |
| Keyword Planner needs billing details; Tools, Keyword Planner, "Get search volume and forecasts" | support.google.com/google-ads/answer/7337243 |
| Paid and organic report: Campaigns, Insights and reports, Report editor, Basic; needs Search Console linked | support.google.com/google-ads/answer/3097241 |
| Performance Max campaigns take negative keywords, for Search and Shopping | support.google.com/google-ads/answer/15726455 |
| In Performance Max negative keywords are a restrictive control; for the own name Google advises brand exclusions, which also cover misspellings and variants and apply to Search and Shopping ads | support.google.com/google-ads/answer/16668865 and .../16669487 |
| Channel "AI Assistant" for visits from ChatGPT, Gemini, Copilot and others; AI Overviews and AI Mode count as "Organic Search" | support.google.com/analytics/answer/9756891 |

## Not confirmed, so not in the skills as a fact

- How many characters of a title or description are seen. Google names no number. The 55 and 150 are called a working guide.
- How other sellers' pages are judged against yours, and any measure of difficulty. Google publishes none.
- Whether an exact negative keyword also stops close variants. The page that used to say it did not open.
- What ChatGPT or Claude do with noindex, nosnippet or max-snippet. Their pages about robots do not say it.
- Whether ChatGPT or Claude read llms.txt. Their pages about robots do not mention it.
- The words of the page source menu in every browser.
