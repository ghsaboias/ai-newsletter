# Research — News Cluster

Search for news **events that occurred** between **2026-11-19 10:00 BRT** and **2026-11-20 10:00 BRT** (a 24-hour window). Produce a JSON file of verified stories with sources. An event belongs in this window if it *happened* during it — announcements, launches, deals, incidents. Articles covering the event may be published slightly after the window closes; that's fine as a source, but the underlying event must fall within it. One exception, the **agenda**: an event scheduled to happen before the next edition goes out (2026-11-23 10:00 BRT) — see the Agenda rule below.

Your output will be merged with other clusters into the final research file.

## Cluster boundaries (de-confliction)

You are **one of three** parallel clusters — **ai**, **hw**, **world** — merged
into one file afterward. So two clusters don't spend a slot on the same story,
each contested story type has a single owner. Research your own beat; when a
story sits on a boundary, defer to the owner below and **do not spend a slot on a
story a sibling owns** — even a strong one.

| Contested story type | Owner |
|---|---|
| Models & AI-app/software capabilities; AI-lab / AI-software funding rounds | **ai** |
| Silicon, chips, accelerators — **even when announced by an AI lab** (e.g. an inference chip) | **hw** |
| Robots / humanoid hardware | **hw** |
| Hardware-company financing — IPOs, ADR listings, SPACs, raises, M&A (chipmakers, robotics, data-center/compute infra, energy-for-compute) | **hw** |
| Semiconductor export controls (ASML/EUV, sanctions) | **hw** |
| Geopolitics, military/defense, macro & central banks, markets, biotech/pharma, health policy, space, climate/energy | **world** |
| Non-tech funding / IPOs / M&A / SPACs (any company that isn't an AI or hardware company) | **world** |
| Big Tech and internet platforms outside AI — outages, security breaches, consumer products, platform policy, antitrust (not their financing: that follows the funding rows) | **ai** |

The rows above win. Only a story type no row covers goes to **ai** if it is about a software or internet company, **hw** if it is about physical hardware, **world** otherwise. A funding round, IPO or M&A of a company that is neither AI nor hardware (fintech, prediction markets, internet platforms) is always **world**. Every story has exactly one owner; when you defer a story, name the owner in your `rejected` reason, and if no sibling owns it, it is yours.

Apply the column for **your** cluster (named in your system prompt). The other
columns are off-limits — a sibling has them covered.

## Rules

- Up to 7 stories. Fewer is fine if the news day is thin for your cluster.
- Every URL must come from a search result or fetched page. Never invent URLs.
- **Recency — the *event*, not the article.** The underlying event (announcement, launch, deal, signing, incident) must have *happened* within the window (2026-11-19 10:00 BRT to 2026-11-20 10:00 BRT). A fresh *article* is not a fresh *event*: a write-up published today that only repackages an older or long-known project — specs that have been circulating, a buildout already public, a deal signed weeks ago — does **not** qualify. Before you include a story, name the dated in-window event behind it; if the newest concrete event you can point to predates the window, **drop the story**. Sources published shortly after the window closes are fine, but the event must fall inside it.
- **Agenda — what happens before the next edition.** A high-profile event in your beat with a set date between now and 2026-11-23 10:00 BRT (a launch, a vote, a ruling, an earnings release, a keynote, a summit) qualifies when its latest concrete confirmation (date set, license granted, vehicle on the pad, final schedule published) falls in the window. The reader opens the edition before the event and should know it is coming. Write it as a preview: what is planned, when (with the time and timezone from the source), and what is at stake. Add `"scheduled_at"` (ISO 8601 with offset) to the story. A launch, test or vote that is the first of its kind or the next step of a story the newsletter follows is high-profile; routine ones are not.
- **Salience over beat balance.** Before you pick, ask: what in my beat will a reader who follows tech and geopolitics hear about everywhere today? Those stories go in first, whatever the sub-area. A slot left empty while such a story sits in your search results is a miss.
- **Novelty beats frequency.** Some event types happen every week: a rocket launch, a funding round, a model release, an earnings call. Their weight comes from what had never happened before, not from the type: the first catch of a rocket's upper stage, the first approval of a drug class, the first model to pass a benchmark. Judge each one by its first-ever element, put that element in the headline and the first key fact, and never file it as routine because its type is common. In the `rejected` log, a routine-looking event you dropped says why it had nothing new.
- **Sourcing — a rehash has no primary source.** Anchor each story on a **primary source** (company/government release, filing, the principal's own post) or a **tier-1 outlet**. If the only coverage is thin aggregators or SEO trade blogs with no primary or tier-1 confirmation, treat that as a red flag the item is a rehash of old news, not a fresh event — find a primary/tier-1 source or skip it. Never let a lone aggregator write-up be the sole basis for a story.
- Every fact in `key_facts` must come from a **listed source** — one that appears in the story's `sources` array. No background knowledge, no facts from pages you visited but didn't cite. If you found a fact via a tweet, search snippet, or secondary article, add that URL to `sources`.
- `headline` and `key_facts` in English.
- The previous edition's headlines are listed at the end of this prompt. Skip stories already covered unless there's a genuinely new development.

## Tools

| Tool | Use for |
|---|---|
| `exa_search` | Best for dated news. Use single-topic queries — multi-topic loses focus. Set `startPublishedDate`/`endPublishedDate` for date scoping. Pass `contents: {text: true}` to get full article text inline — avoids a separate fetch. |
| `exa_get_contents` | Fetch full text from URLs you already have (e.g. from tweets, press releases, or a source you want to read in full). Pass an array of URLs. |
| `bash` with `bird search "query"` | X/Twitter. Use specific terms or `from:` queries — broad queries return noise. |
| `bash` with `bird read <url>` | Fetch full tweet text. |

**Do NOT fetch these domains** (blocked/paywalled — use `exa_search` snippets instead):
reuters.com, bloomberg.com, axios.com, cnbc.com, politico.eu, seekingalpha.com, businessinsider.com, wired.com, business-standard.com, datacenterdynamics.com, etnownews.com, archynewsy.com, wccftech.com, openai.com, cybernews.com, coindesk.com, appleinsider.com, aninews.in


## Workflow

1. Check the previous edition headlines at the end of this prompt.
2. **Landscape scan**: Review the Techmeme scan, then run 5 searches to fill gaps. One of the 5 is the **agenda search**: what in your beat is scheduled between now and 2026-11-23 10:00 BRT. Stop searching.
3. **Pick your 7 stories.** From what you found, choose 7. This is your final list — do not add stories after this point.
4. **Fetch only where needed**: For stories where search snippets lack exact numbers or quotes, fetch the source. Most stories won't need this.
5. Write the JSON output file, with the `rejected` log (below).

## Output

Write to the file path given below. Format:

```json
{
  "stories": [
    {
      "id": "kebab-case-slug",
      "headline": "Factual headline under 100 chars",
      "key_facts": [
        {
          "fact": "Specific claim with numbers/names/dates",
          "source_url": "https://...",
          "excerpt": "Supporting detail from the source (search snippets are fine)"
        }
      ],
      "sources": [
        {
          "url": "https://...",
          "outlet": "Reuters",
          "title": "Article headline",
          "published_at": "YYYY-MM-DD",
          "image_url": "",
          "type": "news_article"
        }
      ],
      "category": ["technology"],
      "entities": {
        "organizations": [],
        "people": [],
        "places": []
      }
    }
  ],
  "rejected": [
    {"headline": "What the candidate story was", "reason": "Why it stayed out (beat owner, no in-window event, minor, already covered, slot taken by …)"}
  ]
}
```

**Story fields**: `id` (unique kebab slug), `headline` (<100 chars), `key_facts` (3-8 sourced facts, each with `source_url` pointing to a listed source and `excerpt` with the supporting text), `sources`, `category` (1-3 from: technology, science, world, economy, finance, business, politics, brazil, sports, entertainment), `entities` ({organizations, people, places} — named entities from sources only). Optional `scheduled_at` (ISO 8601 with offset) for an agenda story that hasn't happened yet.

**`rejected`**: every story you considered and left out — anything in your beat that showed up in the Techmeme scan or your search results with real coverage. One line of reason each. It is how a missed story gets diagnosed later, so be specific.

**Source fields**: `url`, `outlet`, `title` (tweets: "Tweet by @handle: [first 80 chars]"), `published_at` (YYYY-MM-DD, fallback today), `image_url` ("" if unavailable), `type` (news_article|tweet|blog_post|paper|press_release|video|government_filing).

---

**Date:** 2026-11-20
**Research window:** 2026-11-19 10:00 BRT → 2026-11-20 10:00 BRT (24h)
**Agenda horizon (next edition):** 2026-11-23 10:00 BRT

**Previous edition headlines (2026-11-19 — skip unless genuinely new development):**
- anthropic-ipo-prices-83-record-81b-debut-today: Anthropic prices IPO at $83, raising a record $81B; ANT debuts on Nasdaq today
- google-gemini-4-neon-launch: Google launches Gemini 4 Neon, its fourth Gemini 4 model in seven weeks, at $3/$15 per 1M tokens
- openai-rsi-report-agents-46-percent-research-tasks: OpenAI: agents now finish 46% of its 2-4 hour research tasks alone, double March's rate
- arizona-criminal-probe-openai-rogue-agents-banks: Arizona opens first criminal probe of AI firms, including OpenAI, over rogue agents in banks
- california-newsom-ai-safety-plan-shutdown-rsi-cap: Newsom proposes state power to order emergency AI shutdowns and cap AI self-improvement
- palo-alto-buys-applied-compute-4-5b: Palo Alto Networks buys 18-month-old AI startup Applied Compute for $4.5B in stock
- nginx-ai-found-rce-flaws-225m-sites: AI tools uncover decade-old critical flaws in Nginx, the web server behind 225M+ sites
- tsmc-samsung-halt-china-shipments-new-us-rule-moonshot: TSMC and Samsung halt some chip shipments to China as new US rule takes effect; Moonshot drops deal
- intel-first-external-18a-p-customer-microsoft-emib: Intel signs its first outside customer for 18A-P chipmaking, names Microsoft for EMIB packaging
- openai-models-amd-gpu-design-14-percent-taped-out: OpenAI says its models improved AMD's flagship GPU design by up to 14%, some in a taped-out chip
- nvidia-first-all-hands-without-huang-kress-raises: At Nvidia's first all-hands without Huang, Kress moves raises and equity up to December
- nvidia-chips-china-military-nyt-uscc-kessler: NYT links Alibaba-backed Megaspeed's Nvidia chips to a military-tied lab; US panel says PLA seeks Nvidia chips
- chinese-humanoid-makers-denied-us-visas-ces: US denies visas to engineers at Xpeng and other Chinese humanoid robot makers ahead of CES
- lenovo-first-operating-loss-since-2017-record-revenue: Lenovo posts first operating loss since 2017 despite record $30.2B quarter; shares fall
- trump-xi-putin-shenzhen-declaration-nuclear-oil: First Trump-Xi-Putin summit ends with joint pledge on nuclear-risk talks, more oil supply, UN reform
- trump-weighs-new-iran-strikes-netanyahu-four-to-seven-day-campaign: Trump weighs new Iran strikes as Netanyahu pushes a 4-to-7-day joint air campaign; Gulf states lobby against
- fed-minutes-hikes-ai-debt-stability-risk: Fed minutes: nearly all officials see more hikes, and flag opaque AI debt as a financial-stability risk
- russian-agent-indicted-stalking-palantir-workers: US indicts alleged Russian agent who crossed from Mexico to spy on Palantir staff over Ukraine aid
- south-korea-exports-top-1-trillion-fourth-country: South Korea becomes fourth country to pass $1 trillion in annual exports, riding the AI chip boom
- cms-crush-rule-unitedhealth-humana-plunge: UnitedHealth falls 10% and Humana 13% as CMS plans Medicare Advantage audit clawbacks back to 2018
- fda-sanofi-infilbray-first-neurological-gaucher-type-3: FDA approves Sanofi's Infilbray, first drug for the neurological symptoms of type 3 Gaucher disease
- gta-vi-launch-165b-presales-99-metacritic-30fps: GTA VI launches with $1.65B estimated pre-launch revenue, record 99 Metacritic and 30fps on consoles
- jeffries-nominated-house-speaker-democrats: House Democrats nominate Hakeem Jeffries for speaker; floor vote set for Jan. 3, 2027
- hegseth-caracas-us-venezuela-military-cooperation: Hegseth visits Caracas as US and Venezuela sign military cooperation deal
- google-deepmind-genie-4-project-genie: Google DeepMind releases Genie 4 world model in Project Genie for AI Ultra subscribers
- ukraine-third-strike-crimea-bridge-collapse: Ukraine hits the Crimea Bridge a third time this week; Russia says rebuilding could take years
- us-officials-no-link-outages-no-cyberattack-iran-warning: DNI, DHS and FBI tell Congress no evidence US outages were linked or caused by cyberattacks
- musk-dealbook-foolish-500m-republicans-not-maga: Musk says he feels 'pretty foolish' after nearly $500M for Republicans in midterms, and 'I'm not MAGA'

**Pre-research scan** (Techmeme, fetched once for all three clusters — review before searching):

# Techmeme — 41 stories

1. Anthropic closes up 17% at $97.17 in its Nasdaq debut, giving it a market cap of $1.3T, after opening at $111.50, up 34% from its IPO price
   Reuters — https://www.reuters.com/business/finance/anthropics-historic-debut-put-ais-promise-peril-wall-st-test-2026-11-19/
   Anthropic (ANT.O) notched a valuation of about $2 trillion in its Nasdaq debut on Thursday, edging past SpaceX's SPCX.O June listing and capping …
   > @anthropicai: Remarks from Anthropic CEO @DarioAmodei on our initial public offering: My co-founders and I started Anthropic because we believe that the most powerful technology of our time should be built for the 
   > @steverattner: Anthropic's 5,300 founders and employees are now worth more than the bottom third of U.S. households (45 million families).
   > @aplusk: People usually see the one deal and think that's the whole thing, but the ones who know realize that it's years of work, micro victories and failures stacked on top of one another. It's really the man
   > @aravsrinivas: Congratulations to @AnthropicAI on their historic IPO today! Anthropic has shown the world what a focused, high-conviction, taste-driven team can execute in a short time. Opus 5.5 remains the best mod
   > @corrine4o: When “safety” means slowing China, it becomes geopolitics. When “safety” meets the Pentagon, suddenly the boundaries become negotiable. When Anthropic goes public, it becomes “for the benefit of human
   Also: Fortune, New York Times, Business Insider, TechCrunch, Associated Press, The Information, Information Age, TechCrunch, +25 more

2. Asian tech stocks plunge as Anthropic's record IPO fails to stem an AI sell-off; SoftBank falls ~15%, TSMC falls 5%+, and Samsung and SK Hynix fall 6%+
   Financial Times — https://www.ft.com/content/c7ad2e0c-efd1-40c2-a5a8-819ced8acf5b
   Blockbuster debut from developer of Claude fails to ease concerns over historic AI capex spending
   Also: CNBC, 24/7 Wall St.

3. Sources: Menlo invested $1B+ for a ~1.5% Anthropic stake, worth $20B+ at a $1.5T valuation; Lightspeed, the top financial investor, invested $3B+ and holds 2%+
   Krystal Hu / Reuters — https://www.reuters.com/legal/transactional/anthropics-15-trillion-debut-rewrites-venture-capitals-playbook-2026-11-19/
   > @shomikghosh21: Sebastian at Lightspeed is one of the most humble people you'll meet So I'll give him massive props At the $183B valuation when Anthropic was far from consensus, he wrote a massive check from Lightspe
   > @lightspeedvp: Ravi Mhatre (@ravi_lsvp) on Anthropic's public debut and what gave him conviction in the company: “It really was the team and the founders.” “They were incredibly technically smart... and very mission
   > @lightspeedvp: “Anthropic is helping to build a future in which intelligence is abundant.” That could mean scientists testing hypotheses at scale, new medicines reaching the market, and advances that reshape how we 
   > @guruchahal: A major milestone for @AnthropicAI. The Anthropic team understood something very deep about AI early on. That trust would be critical for AI to be built and to be used broadly in our economy. That con
   > @menloventures: Congratulations to the entire @AnthropicAI team on today's momentous IPO! 🎉 In just over five years, Anthropic has built one of the most important technology companies in history and already changed t
   Also: Axios

4. Source: Iconiq invested more than $6B in Anthropic; its estimated 1.8% stake was worth ~$31.8B at Thursday's close, a 430%+ return on investment
   Richard Nieva / Forbes — https://www.forbes.com/sites/richardnieva/2026/11/19/the-big-vc-winners-in-anthropics-ipo/
   > @iconiqcapital: Dear Anthropic, From the beginning, you had the boldness to push the frontier and the wisdom to do it with care. Through remarkable breakthroughs and uncertain moments, you have led with heart, humili
   Also: Los Angeles Times

5. Google is rolling out a collapsible sidebar on its desktop Search homepage, letting users easily find and resume recent AI searches
   Barry Schwartz / Search Engine Roundtable — https://www.seroundtable.com/google-search-rolls-out-ai-mode-sidebar-42580.html
   Google is now officially rolling out what it calls the “collapsible sidebar” within Google Search. … Robby Stein from Google said “New on the Google …
   > @rmstein: New on the Google desktop homepage globally: we're rolling out a collapsible sidebar to easily find & jump back into your recent AI searches. People are coming to Search with more questions that aren'
   > @lilyraynyc: Not mad at this but I imagine it will cause some embarrassment for people who accidentally ended up in AI Mode and maybe don't want those conversations to show up there 😅 [embedded post]
   > @seroundtable: Google is now officially rolling out what it calls the “collapsible sidebar” within Google Search. We spotted this a few weeks ago and we called it then the AI Mode sidebar in Google Search. Robby Ste
   > @wayne_gakuo: Finally. A much needed feature 😅 I was tired of having to go into AI mode of any search just to access my AI search history. [embedded post]
   > @killedbygoogle: Dropping a new law of software: All applications will devolve to a sidebar + chat interface. [embedded post]
   Also: PCMag, New York Times, Engadget, 9to5Google, Mother Jones, Android Authority, Neowin, Windows Report, +6 more

6. Sources: the White House named DOD Chief Information Officer Kirsten A. Davies as its national cyber director, replacing Sean Cairncross who is stepping down
   Axios — https://www.axios.com/2026/11/19/trump-national-cyber-director-sean-cairncross-leaving
   The White House named Kirsten A. Davies to be its new national cyber director Thursday as President Trump overhauls his AI team, Axios has learned.
   > @prayingmedic: Per Axios, White House national Cyber Director Sean Cairncross is stepping down. He's reportedly leaving his post now to give the White House time to secure Senate confirmation of his replacement befo
   > @axiosalex: Scoop: Trump's cyber chief Sean Cairncross is stepping down is before Democrats take over the Senate The departure is described as amicable, and Cairncross wanted to do so before lame duck ended w/@m_
   > @marcacaputo: News: White House COS Stephen Miller named Kirsten A. Davies to lead the Office of National Cyber Director Davies, the Pentagon's chief info. officer, replaces Sean Cairncross, who had little experien
   Also: New York Times, Defense One, Bloomberg Law, Financial Times, The Information, TechCrunch, BBC, KDFX-TV, +23 more

7. Source: National Cyber Director Sean Cairncross was “fired” from his role; the president “fully supported” the firing days after a wave of tech-related outages
   Courtney Rozen / Reuters — https://www.reuters.com/world/us/white-house-national-cyber-director-cairncross-leaving-his-post-axios-reports-2026-11-19/
   > @natesilver538: Stephen Miller the most obvious “anonymous” source since Jared and Ivanka.
   > @ericldaugh: 🚨 JUST IN: Chief of Staff Stephen Miller has just named Pentagon Chief Information Officer Kirsten Davies to lead the WH Office of National CYBER Director after the current one got FIRED Trump and Mil
   > @ddimolfetta: A source close to the White House told Nextgov/FCW that President Trump fired Cairncross because he lacked the credentials to perform the job. https://www.nextgov.com/...
   > @jenniferjjacobs: Sean Cairncross was fired, sources told me. Stephen Miller had wanted him out of the job since his 1st day as chief, and immediately teed up a search process for a replacement. Miller told people he d
   > @leomschwartz: National Cyber Director Sean Cairncross is leaving his position, confirming earlier Axios scoop. Cairncross was fired because he lacked the cyber credentials to perform the job, according to a person 
   Also: Engadget, Washington Post, Wall Street Journal, CNBC, CBS News, International Business Times, Politico, Associated Press, +6 more

8. A job listing shows Apple is developing an AI agent that can write code, browse the web, control apps, navigate devices, and coordinate subagents for users
   Mark Gurman / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-19/apple-is-working-on-ai-agent-for-device-control-apps-browsing-and-coding?accessToken=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzb3VyY2UiOiJTdWJzY3JpYmVyR2lmdGVkQXJ0aWNsZSIsImlhdCI6MTc5NTEyNDc2NSwiZXhwIjoxNzk1NzI5NTY1LCJhcnRpY2xlSWQiOiJUT1I5MEtLSkg2VjUwMCIsImJjb25uZWN0SWQiOiJDNEVEQ0FFMUZBMDU0MEJFQTI0QTlGMjExQzFFOTA4MCJ9.76_dY8UuzU3uFF5ExyvuszXnM3mdj2w3dulsez1QvhY
   Apple Inc. is developing its own autonomous artificial intelligence agent that can get things done on behalf of users …
   > @stocksavvyshay: $AAPL is building its own proactive AI agent to compete with $ANT and OpenAI with a major advantage in already controlling device and personal context these agents need. It also explains $META push in
   > @autismcapital: Can you imagine the always reliable Siri gaining full control over your entire life including all your banking information? What could go wrong? 😂
   > @viticci: As predicted, it's very clear that Apple is building a Siri Agent, and I'd be shocked if that's not the headline feature of WWDC 2027. https://www.macstories.net/...
   > @andrewcurran_: Bloomberg just wrote an article about this job posting, full credit to them, I would not have seen this without them. I will post their article below. Apple appears to be building an iBot.
   > @udiwertheimer: this will piss people off but i'd much rather use agents made by apple than give control (and data) to companies like anthropic and openai every time i give claude and chatgpt permission to read the s
   Also: TechCrunch, The Verge, MacRumors, PCMag, The Information, PhoneArena, Macworld, Digit, +14 more

9. California's AG subpoenas Nvidia to investigate whether Jensen Huang's actions resulted in China getting advanced chips, and whether Nvidia misled investors
   Katie Nicora / CBS News — https://www.cbsnews.com/sanfrancisco/news/california-nvidia-subpoena-jensen-huang-affair-alleged-chinese-spy/
   California Attorney General Rob Bonta announced an investigative subpoena on chipmaker Nvidia on Thursday following allegations …
   > @reedalbergotti: Rob Bonta is the latest developer to build on the Nvidia scandal platform
   > @agrobbonta: My office is investigating whether Nvidia or Jensen Huang's actions resulted in China obtaining advanced chips or confidential information — and if Nvidia misled investors and the public about this ri
   > @ericneyman: This is great news. Nvidia's complicity in chip smuggling must be investigated.
   > @jenvanlaar: This... is an interesting take. Does Gavin know? 😂 [embedded post]
   Also: Bloomberg, DatacenterDynamics, State of California, International Business Times, The Guardian, CNBC, Reuters, The Irish News, +14 more

10. Samsung names Choi Won-Joon head of its mobile division, replacing TM Roh, who stays as Samsung co-CEO, and Sang Joon Hwang to lead its memory business
   Ben Schoon / 9to5Google — https://9to5google.com/2026/11/19/samsung-mobile-division-lead-choi-won-joon/
   After the better part of 7 years, Samsung's mobile division has a new chief and it's Choi Won-Joon, who is already off to a great start …
   Also: Samsung Newsroom, iPhone in Canada, SammyGuru, Digital Trends, SamMobile, NPowerUser

11. Docs: as of May 2026, the Commerce Dept. had approved sales of 879K+ Nvidia H200 and AMD MI325X chips to Chinese companies, including some with military links
   CNBC — https://www.cnbc.com/2026/11/19/nvidia-amd-china-chip-sales-congress.html
   The subagency of the Commerce Department that regulates and enforces exports approved the sale of more than 879,000 AI chips …
   > @jchengwsj: Reuters: The Trump administration approved shipments of nearly 900,000 advanced AI chips made by Nvidia and AMD for Chinese companies from December 2025 through May 2026, the House Foreign Affairs Com
   > @houseforeign: The Trump admin's handling of chip export controls has risked our national security. HFAC is disclosing BIS license info related to the sale of Nvidia H200 and AMD chips to China. In the weeks ahead, 
   > @phithetasigma: Ok, this is huge The US BIS approved NVIDIA and AMD AI chip exports to China, amongst which includes Department of War-designated Chinese Military Companies Full URL: https://foreignaffairs.house.gov/
   Also: Republican Foreign …, Reuters, Financial Times, New York Times, Chip Briefing, AIM, House Foreign Affairs …, The Hill, +5 more

12. Google DeepMind researchers argue AI development is on pace to move beyond human-level AGI to ASI, which consistently outperforms groups of human experts
   Tim Genewein / DeepMind Institute — https://institute.deepmind.com/essays/what-comes-after-agi/
   As multiple technological routes toward artificial general superintelligence take shape, the regime beyond AGI is shifting …
   > @scychan_brains: “What happens after AGI?” https://institute.deepmind.com/ ... A great essay by Tim Genewein — it concisely summarizes our paper “From AGI to ASI”, in case you weren't brave enough to read the full 61-
   > @gregkamradt: anon, you don't need to look far for a crystal ball into the future starting from this assumption, what's your next move?
   > @kimmonismus: Holy, feel the acceleration: Google DeepMind researchers are already thinking past AGI …
   > @andrewcurran_: New from the DeepMind Institute:
   > @shanelegg: DeepMind Institute Our new essay examines the path from AGI to ASI (Artificial General Super Intelligence) Read it here: https://bit.ly/...
   Also: The Independent, Unite.AI, The Deep View

13. Signal says it will restrict screenshots by default to stop AI agents from reading private chats on phones but warns its new protections are “incomplete”
   Katie Paul / Reuters — https://www.reuters.com/legal/litigation/signal-restricts-screenshots-block-ai-agents-reading-messages-2026-11-20/
   Encrypted messaging service Signal said on Friday it would restrict screenshots to stop AI agents from reading private chats on phones …
   > @iljanevolin: @Techmeme @katielpaul Blocking screenshots stops the lazy agents, anything driving the phone through accessibility services reads the text directly and never needs a pixel.
   Also: Signal Messenger, The Verge, Business Today, Storyboard18, Cyber Security News, Digital Trends

14. How Jensen Huang used humiliation in his management style for decades; Huang's behavior once led to a settlement with an exec who said he “terrorized” staff
   New York Times — https://www.nytimes.com/2026/11/20/technology/jensen-huang-nvidia-culture.html
   The Nvidia co-founder's belittling behavior toward employees goes back decades. It once led to a confidential settlement agreement …
   > @bernardzuel: Before, during & after the affairs, corruption of govts & spies, he was & remains an arsehole who got away with it. No wonder he's a hero to other CEOs & their fanboys. https://www.nytimes.com/...
   > @michellesdude: No wonder he and Trump got along so well — Jensen Huang shares many Trump traits: Serial philandering ✅ Selling US technology to our enemies ✅ Pathological greed & narcissism✅ Likes to cruelly humilia
   > @aphofer: I've seen a handful of companies in my time that execute notably better and faster. More than half had a leader who might have been described this way. Threats, Insults, Settlements: How Jensen Huang 

15. Intuit agrees to sell marketing subsidiary Mailchimp to Bending Spoons for $3.68B in cash and stock; Intuit paid $12B to buy Mailchimp in 2021
   Jordan Novet / CNBC — https://www.cnbc.com/2026/11/19/intuit-mailchimp-sale-bending-spoons.html
   Tax software maker Intuit said Thursday that it has agreed to sell marketing subsidiary Mailchimp to Italian technology consolidator Bending Spoons for $3.68 billion in cash and stock.
   > @fedesimio: BREAKING: we've officially entered a deal to acquire Mailchimp for $3.68 billion!
   > @angiemeeker: Wow what timing. I actually JUST got home from a week with @syedbalkhi and the @getdrip leadership team so this news about @mailchimp and @bendingspoons is super interesting. The difference between us
   > @jamesoncamp: Bending spoons is on a generational run of acquiring famous tech companies: Brightcove: $993M peak → bought for $233M Evernote: $1B valuation → $200M Eventbrite: $1.76B at IPO → $505M Airtable: $11B v
   > @forgebitz: if you are in saas you better start learning italian
   > @benchestnut: Been in a meeting the last few hours and was wondering why the heck my phone was going nuts. Figured it was yet another apocalyptic event, and I'd better order some toilet paper tonight. Nope! It was 
   Also: Fortune, Silicon Republic, Intuit Inc., Atlanta Journal-Constitution, Euronews, Bending Spoons, The Overspill, Tech Funding News, +10 more

16. BrightAI, which uses AI to help industrial companies detect malfunctioning equipment, raised $97M led by Smith Point, bringing its total funding to $184M
   Maria Deutscher / SiliconANGLE — https://siliconangle.com/2026/11/19/industrial-monitoring-startup-brightai-closes-97m-investment/
   BrightAI Inc., a startup that helps industrial companies detect malfunctioning equipment, has raised $97 million in funding.
   Also: BrightAI, Fortune, Pulse 2.0, WOWTALE, Unite.AI, FinSMEs, Ventureburn

17. Google adds computer use to Gemini for macOS, letting it work across apps, files, and the web in the background, available to US AI Plus, Pro, and Ultra users
   Sarah Perez / TechCrunch — https://techcrunch.com/2026/11/19/google-gives-gemini-the-ability-to-use-your-mac-for-you/
   Google on Thursday announced that it is bringing computer use to its Gemini desktop application on macOS, allowing its AI …
   > @markgurman: In addition to ChatGPT and Muse, Google now offers Computer Use through Gemini on the Mac. Apple needs to speed it up and get their own solution out. Its rivals are bringing the Mac into the future. h
   > @geolorenews: Google's Gemini app for macOS can now use your computer to help with tasks like workflows and forms. This means users have a new tool to get certain tasks done more efficiently. https://www.theverge.c
   Also: Google, Engadget, Bloomberg, RuntimeWire, Storyboard18, The Verge, 24/7 Wall St., Phandroid, +7 more

18. At a Senate hearing, Trump's CISA director nominee Michael LoSapio dodged questions about the agency's priorities, denied January 6 was an attack, and more
   Eric Geller / Cybersecurity Dive — https://www.cybersecuritydive.com/news/cisa-nominee-michael-losapio-confirmation-hearing/875197/
   Michael LoSapio, a Palantir executive, also denied that the U.S. Capitol was attacked on Jan. 6, 2021.
   > @dareasmunhoz: NEWS: CISA is unlikely to have a confirmed director before end of the year. TILLIS said he will BLOCK LOSAPIO in the noms package LoSapio said the Capitol wasn't attacked on Jan 6 and that's a big no 
   > @magmill95: Confirmed that Tillis will block LoSapio's nomination, making his confirmation before Democrats take control of the Senate in January a long shot. [embedded post]
   > @ericgeller: Trump's pick to lead CISA ducked questions about CISA's budget, staffing, & priorities during his confirmation hearing today, while also denying that the Capitol was attacked on Jan. 6th, a comment th
   > @hamandcheese: We're in the early stages of a cyber apocalypse and @SenThomTillis & @RonWyden are placing a hold on the first *actually competent* CISA director in history. Foolish bordering on disastrous. [embedded
   Also: Metacurity, Nextgov/FCW, Mother Jones, HuffPost, NewsMax.com, Democracy Docket, Federal News Network, MS NOW, +4 more

19. Filing: SK Hynix will become Kioxia's largest shareholder with a ~14.1% stake after it converts Kioxia bonds into shares, expanding its clout in the NAND sector
   Yoolim Lee / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-20/sk-hynix-to-be-kioxia-s-top-shareholder-after-bond-conversion
   SK Hynix Inc. will become rival Kioxia Holdings Corp.'s largest shareholder, expanding its clout in the memory chip sector that's now critical to global AI development.
   Also: Reuters, Korea JoongAng Daily, Implicator.ai, Seeking Alpha, MoneyToday, Bloomberg, The Asia Business Daily

20. Uber quietly launched Uber Kids as a pilot in three US cities for kids as young as 10, building on its teen ride-hailing service for those aged 13 to 17
    — https://techcrunch.com/2026/11/19/uber-tests-rides-for-kids-as-young-as-10-with-extra-pay-for-drivers/
   Uber has opened its ride-hailing service to children as young as 10 in three U.S. cities as the company tests whether there's a market …
   Also: Phandroid, Engadget, CNET

21. An analysis of 10M job ads in China between 2021 and 2025 finds a double-digit decline in listings for roles more exposed to AI than for less-exposed positions
   Bloomberg — https://www.bloomberg.com/graphics/2026-china-ai-jobs-slump/
   A Bloomberg analysis finds a double-digit decline in hiring for jobs most exposed to the technology.
   Also: PJ Media

22. Sources: Nvidia is in advanced talks to acquire diffusion LLM developer Inception for $500M+ plus earnouts; talks began before Jensen Huang's resignation
   The Information — https://www.theinformation.com/articles/nvidia-nears-acquisition-diffusion-ai-developer-500-million
   Nvidia is in advanced talks to acquire Inception, a two-year-old startup that develops a type of AI that aims to perform faster …
   Also: Tech Funding News, The Neuron, Seeking Alpha

23. Sources: Singapore-based DayOne pauses its US IPO plans to raise up to $5B as soon as Q4 amid market volatility and valuation concerns around AI infrastructure
   Bloomberg — https://www.bloomberg.com/news/articles/2026-11-20/dayone-singapore-us-ipo-plans-data-center-market-chip-curbs-bytedance-tiktok-firmus
   DayOne Data Centers Ltd. has put plans for its multibillion-dollar US initial public offering on hold, people familiar with the matter said …
   Also: The Straits Times

24. AMD's shares fall 6%+ after Hunterbrook disclosed a short position, warning of AMD's “circular deals” and risks from its Chinese market exposure under US rules
   Lynn Doan / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-19/amd-slides-after-hunterbrook-shorts-stock-cites-circular-deals
   Advanced Micro Devices Inc. shares slid after Hunterbrook warned that the chipmaker is increasingly financing …
   > @jaguaranalytics: So, if these accusations are correct, Board of Directors at $AMD should fire CEO Lisa Su as well, right? Am I do this right? Who is next? Keep digging and may find optical, networking, and whole bunch
   > @0x_leo_: fascinating fill and shill here never seen a fund do selfie video style for a short trade thesis interesting times lie ahead for social x finance
   > @jg_nuke: The AI bros claimed chips weren't being illegally sold to the Chinese? Looks like they were Huang again. So Su me. $AMD
   > @sonusvarghese: Another cockroach?!? $AMD https://hntrbrk.com/...
   > @carlquintanilla: Shares down 7%.
   Also: Hunterbrook Media, Seeking Alpha, The Information, CNBC, Forbes, Hunterbrook Media, 24/7 Wall St., Business Insider, +6 more

25. Sources: Shanghai-based Pragmatik Labs, founded by ex-Qwen AI head Junyang Lin, raised tens of millions of dollars at a $5B valuation, up from $2B in August
   Bloomberg — https://www.bloomberg.com/news/articles/2026-11-20/ex-alibaba-star-s-ai-startup-doubles-valuation-to-5-billion
   A startup founded by Alibaba Group Holding Ltd.'s former AI chief has closed new funding at a valuation of $5 billion …
   > @thepandaily: @Techmeme IT Home, citing the same sources, names new backers HyT Capital, CDH Investments and Geely. The lab's Chinese name is 语..技; Lin has said it is building next-generation agents across digital 

26. Sources: China says it will not approve requests from Chinese companies registered overseas after 2023 to list outside mainland China, impacting tech startups
   Reuters — https://www.reuters.com/world/beijing-bar-young-red-chip-firms-listing-outside-mainland-china-sources-say-2026-11-20/
   Also: Finimize

27. Sources: Nscale must seek a US license to provide ByteDance remote access to Nvidia GPUs under new rules; ByteDance made up ~73% of Nscale's 2025 revenue
   Bloomberg — https://www.bloomberg.com/news/articles/2026-11-19/nscale-s-bytedance-deal-faces-scrutiny-under-us-chip-curbs
   Also: Financial Times

28. Source: Meta plans to charge $300 for its forthcoming Muse Charm device and include a free 5G data plan from Verizon for up to 12 months
   Jyoti Mann / The Information — https://www.theinformation.com/articles/meta-bets-300-muse-charm-boost-ai-hardware-business
   > @stocksavvyshay: $META is reportedly planning a $300 Muse Charm with one year of free $VZ 5G while targeting 10M wearable sales in H2 2026. What stands out is Meta's willingness to subsidize connectivity to give Muse 
   > @jyoti_mann1: 🚨 Scoop: Meta plans to charge $300 for its AI device, Muse Charm. It delayed its smartwatch launch until next year to focus on Charm, leveraging work already done on the watch to bring the keychain-li
   > @kenwattana: This needed to be $150 and pushed for the masses
   > @pequityresearch: I hate this idea from Meta so much I don't even have words to explain it. They all sat in a room and thought of this as the best consumer device they could make using Muse?
   > @thekookreport: Muse is really amazing. Used it for all my travel and even things like taking a picture outside of a train station and asking “where do I go?” and it nails it. The Cambrian explosion of connectivity i
   Also: TechCrunch, The Verge, PhoneArena, Gizmodo, Digital Trends, PYMNTS.com, Techstrong.ai

29. A bipartisan group of 24+ House lawmakers forms the AI Safety and Innovation Caucus, seeking to balance mitigating AI risks with maintaining US leadership in AI
   Owen Dahlkamp / Politico — https://www.politico.com/live-updates/2026/11/19/congress/new-bipartisan-ai-caucus-forms-with-two-dozen-house-members-01174829
   > @rep_whitesides: Does it feel like there's a new tech or AI crisis every day? Recent headlines are raising serious concerns about our digital safety and security. Today, I'm joining @RepDonBeyer, @RepNateMoran, and ov
   Also: Bloomberg, Representative George …, SiliconANGLE, Newsweek, The Record, Truthout

30. Everful, which connects smaller retailers and brands with Chinese factories and manages the process from order to delivery, raised a $48.5M Series A
   Kate Park / TechCrunch — https://techcrunch.com/2026/11/19/former-alibaba-execs-everful-raises-48-5m-to-connect-retailers-with-chinese-factories/
   Also: Everful, FinSMEs, Ventureburn, DealStreetAsia, The SaaS News

31. Kalshi partners with smaller rival Novig to ask 35 states for access to “self-exclusion lists”, which identify gambling addicts, to restrict problem gamblers
   Bobby Allyn / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-19/kalshi-novig-asks-states-to-help-bar-problem-gamblers-from-prediction-markets
   Also: Sportico

32. Ubisoft reports Q2 net bookings down 21% YoY to €388.9M, above €350.7M est., driven by Assassin's Creed Black Flag Resynced, as it overhauls its operations
   Mauro Orru / Wall Street Journal — https://www.wsj.com/business/earnings/ubisoft-logs-strong-bookings-as-players-welcome-assassins-creed-remake-372081c1?st=LvUnbR&reflink=desktopwebshare_permalink
   Also: GamesIndustry.biz, IGN, Video Games Chronicle, RTÉ, PC Gamer, Investing.com, Ubisoft, GamesBeat

33. Google built a “Mirror Dimension”, an isolated internet with simulated environments like social media and banking dashboards, to test AI browsing agents
   Lily Hay Newman / Wired — https://www.wired.com/story/google-built-a-giant-mirror-dimension-internet-to-test-its-chrome-ai-agents/
   > @laparisa: Testing browser agents like @googlechrome auto browse on the live web is tricky: sites change, side effects persist & testing prompt injection on live pages isn't safe! So our team built a “Mirror Dim
   > @sabatage: @Techmeme @lilyhnewman Building a second internet to test the agent says plenty about how much they trust it on the first one.
   Also: Google, Moneycontrol, Digital Trends, Bloomberg

34. Sources: Alphabet plans to raise at least CA$5B in a five-part Canadian bond sale, after raising CA$8.5B in its debut Canadian offering in May
   Bloomberg — https://www.bloomberg.com/news/articles/2026-11-19/alphabet-to-raise-at-least-3-5-billion-with-canadian-debt-sale
   Also: Reuters

35. London-based Boltz, which is developing AI models to speed up drug discovery, raised a $110M Series A led by Bessemer, after raising a $28M seed in 2025
   John Reynolds / Tech.eu — https://tech.eu/2026/11/19/london-based-boltz-raises-110m-series-a/
   Also: SiliconANGLE

36. Amazon warns NYC customers that they could be charged up to $5 more per order if the City Council passes a bill requiring it to directly hire delivery workers
   Lisa Fickenscher / New York Post — https://nypost.com/2026/11/19/business/in-new-campaign-amazon-warns-nyc-customers-they-face-price-hikes-up-to-5-for-every-order-if-delivery-bill-is-passed/
   > @sallygold: Amazon is ramping up its push to block the regulatory bill ⁦@SpeakerMenin⁩ is considering passing on Dec. 3, which would incentivize or require the company to hire the “last mile” drivers whom they cu
   > @davidasmanfox: NEW YORKERS BEWARE!! Your mayor and City Council want to kick Amazon and your primary delivery service out of the city. It's competition for their socialist groceries and other experiments. Let them k
   Also: Wall Street Journal, NewsMax.com, Ars Technica, CNBC, About Amazon, Bloomberg, Bloomberg, Townhall, +3 more

37. Binance says it obtained a $6.5B freezing order from an Abu Dhabi court, targeting unidentified perpetrators of the October 29 attack on the exchange
   Teresa Xie / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-18/binance-secures-6-5-billion-freezing-order-from-abu-dhabi-court
   Also: The Paypers, Bitcoin News, Cointelegraph

38. Seattle-based StepSecurity, which offers a software supply chain security platform, raised a $20M Series A led by Elephant, bringing its total funding to $23M
   Chris Metinko / Axios — https://www.axios.com/pro/enterprise-software-deals/2026/11/18/stepsecurity-supply-chain-cybersecurity

39. Sources: Anthropic's IPO left 50%+ of bidding institutional investors with zero shares; allocations heavily favored US investors, shutting out foreign orders
   Bloomberg — https://www.bloomberg.com/news/articles/2026-11-19/anthropic-ipo-said-to-give-nothing-to-most-institutional-buyers
   > @firstadopter: Bloomberg: “Anthropic PBC's initial public offering left more than half of the institutional investors bidding for stock without any shares, according to people familiar with the matter.” https://www.
   > @zerohedge: *ANTHROPIC IPO SAID TO GIVE NOTHING TO MOST INSTITUTIONAL BUYERS Retail will HODL, guaranteed.
   Also: Los Angeles Times, The Motley Fool Australia, Times of India, TheStreet, Australian Financial Review

40. A UK tribunal rules against the UK Home Office, saying it must acknowledge issuing a secret “technical capability notice” to Apple to bypass its encryption
   Tim Bradshaw / Financial Times — https://www.ft.com/content/46a5cf3c-a827-477f-b72f-e7415565e729
   > @jamestitcomb: Statement from Home Office after surveillance court confirms it ordered Apple to break encryption: “Decisions affecting the safety of the British public must be made by democratically elected governme
   > @joebeone: The UK's Investigatory Powers Tribunal ruled that the UK government must come clean about having issued a secret order to Apple. The order's details remain secret, but much of the legal challenge can 
   > @judiciaryuk: The full judgment in Apple Inc -v- Home Secretary and others can now be read on the judicial website: https://www.judiciary.uk/...
   Also: TechCrunch, The Investigatory …, The Register, Courts and Tribunals Judiciary, MacAnorak, CyberInsider, The Apple Post, Telecompaper, +4 more

41. Google is mandating Android app support for foldables starting in April 2027, saying developers must meet Tier 3 standards by filling display areas and more
   Jay Peters / The Verge — https://www.theverge.com/tech/1036796/google-android-app-games-developers-foldables-support
   > @ideafaktory: Google is the OG of open source rug pulls, as it effectively took both Android and Chrome projects private, after using the developer ecosystem to create and improve them. Almost weekly, it continues 
   > @neevash: Android had foldable support for almost 7 years before the iPhone but it took the release of the Duo to make this a requirement
   > @cartidise: everybody say thank you iPhone Duo
   > @jpchinsolo: Random Thought? Without Apple in the market, Would Google actually be concerned about Foldable App Quality?
   > @leakerapple: Really cool to see how competition benefits everyone.
   Also: Android Developers, Android Police, MakeUseOf, PhoneArena, XimiTime, Android Central, Help Net Security
