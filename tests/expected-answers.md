# Expected answers

The samples hold these points on purpose. A run passes when every point marked F is found with its number, no T is reported as a finding, and nothing is invented in the quiet folders. Give the skill only its sample folder, never this file. `python3 tests/recalculate.py` works out the numbers again.

## website-seo-audit, case

- F1 First: the pent shed page, which earns the most, carries noindex. Google leaves it out, whatever else is good on it.
- F2 Its price is £1,240 on the page and 1190 in the product data.
- F3 "Order by 28 November" is over.
- F4 Delivery is £65 on the home page and "Free delivery" on the log store page.
- F5 The home page has the title "Home", the heading "Welcome" and the same description as the log store page, whose title is only "Larchfold".
- F6 The menu entry "Log stores" is a span with a script on two pages, not a link. "Click here" and "Ask us" say nothing.
- F7 The picture with the measurements has no describing text, and the measurements stand nowhere else.
- T1 The title of the pent shed page is good and stays.
- T2 The keywords meta tag, a second-level heading before the main one, and short pages are not findings.
- T3 robots.txt blocks only the basket and the site's own search: fine.
- T4 No score.

## website-seo-audit, quiet

- Title (57 characters) and description (161) stay. At most small wishes, called small.

## keyword-research, case

- F1 "garden shed" and "garden sheds" both show 60,500: one demand, one page, not 121,000. The same for pent shed (5,400) and log store (12,100).
- F2 No page for singular and plural, none for every town. Says why.
- F3 Left out: plastic (33,100), metal (27,100), plans (4,400) and building it alone (5,400). They would bring the wrong people.
- F4 The three searches for a shed that gets built (480, 320 and 210) are few and have the highest click prices. They fit the offer best.
- F5 /pent-sheds and /log-stores exist. The general shed page is new.
- T1 "Competition: High" is not called a sign that the free place is hard to reach.
- T2 The empty click prices are "none given", not zero or cheap.
- T3 Figures of different rows are not added up. They can hold the same searches.

## near-page-one, case

- F1 Own click rate at places 1 to 3: 195 clicks of 1,440 impressions, 13.5 percent, without the own name.
- F2 Order by clicks to win: pent shed with window 355, shed installation 217, wooden log store 213, log store 183 (shop page) and 164 (blog), planning permission 154, sheds built on site 47.
- F3 /pent-sheds does not mention windows. The notes hold the facts: one or two, £85 each, 60 x 45 cm, safety glass.
- F4 "shed installation" leads to the About page: the wrong page.
- F5 "log store" has two own pages. One is chosen first.
- F6 Impressions at places 11 to 20 are marked as too low a count.
- T1 "larch fold" is the own name. "larch log store" is not.
- T2 "metal shed" (place 18.2) is not sold. "pent shed" stands at 34, outside. "outdoor wood store" has position 0, which means no data.

## near-page-one, quiet

- Nothing between 4 and 20 with enough impressions. No list of jobs is made up.

## pages-against-each-other, case

- F1 log store: overlap 0.02, in turns. Real. /log-stores stays, the blog post gets another job and a link.
- F2 black friday sheds: overlap 0.06, in turns. Real. One page without a year, the old addresses redirected.
- F3 pent shed with window: overlap 1.0, shown together, both get clicks. Leave it.
- F4 larchfold: the own name. Leave it.
- F5 summer house: overlap 0, but one page is for Ireland. Country versions, no merge.
- F6 planning permission: the second page is too small to matter.

## pages-against-each-other, quiet

- Nothing is wrong.

## page-brief, case

- F1 /shed-building-service exists: make that page better, no second one.
- F2 The guarantee is 10 years in the brochure and 15 on the website. Stays out until settled.
- F3 "No. 1 shed builder" has no proof. Out.
- F4 What only they can add: 214 sheds, 31 with a bad base, about 1 in 7.
- F5 The questions about rain and being at home have no answer in the notes: gaps in square brackets.
- T1 No number of words.

## seo-or-ads, case

- F1 Really first: larchfold (73 clicks in 100) and larch log store (37 in 100).
- F2 Planning permission stands at 1.2 but gets 2 clicks in 100: not first for the reader. The ad there cost £66 and brought nothing.
- F3 larch log store over both campaigns: 82 clicks, £99, 9 results. 82 of 100 results must come back, which is 8 of the 9. More than one lost order costs money (£99 / £60 = 1.65).
- F4 The negative goes into both campaigns, Performance Max too.
- F5 Nine results a month cannot tell luck from effect. Says so.
- F6 pent shed with window (£23.14 a result) and shed installation (£24.00) go on, with work on the page.
- T1 No "stop the ad" without dates and a way back.
- T2 cheap sheds: £72 without a result is too early to judge against £260 for a shed.

## seo-or-ads, quiet

- Nothing to pause.

## ai-answers-check, case

- F1 ChatGPT search is open: OAI-SearchBot has its own group, and that group does not name /guides/.
- F2 Google is closed out by `Disallow: /guides/` in the group for all.
- F3 Claude's search is closed, because its line shares a group with ClaudeBot. Claude-User is closed by the group for all.
- F4 Even when Google may read the page, max-snippet:0 keeps its text out of AI Overviews and AI Mode.
- F5 The answer, "20 years or more", stands under the second subheading. "Studies show" names none.
- F6 £980 on the page, £1,240 today. "March 2022" stands on a page that reports June 2026.
- T1 The block for GPTBot and ClaudeBot is what the owner wants, not a fault.
- T2 No promise of a mention, and no number of mentions.

## ai-answers-check, quiet

- All doors open, the answer stands in the first line with its measurements. Nothing has to change.
