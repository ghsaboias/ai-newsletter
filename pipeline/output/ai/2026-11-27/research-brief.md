# Research — News Cluster

Search for news **events that occurred** between **2026-11-26 10:00 BRT** and **2026-11-27 10:00 BRT** (a 24-hour window). Produce a JSON file of verified stories with sources. An event belongs in this window if it *happened* during it — announcements, launches, deals, incidents. Articles covering the event may be published slightly after the window closes; that's fine as a source, but the underlying event must fall within it. One exception, the **agenda**: an event scheduled to happen before the next edition goes out (2026-11-30 10:00 BRT) — see the Agenda rule below.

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
- **Recency — the *event*, not the article.** The underlying event (announcement, launch, deal, signing, incident) must have *happened* within the window (2026-11-26 10:00 BRT to 2026-11-27 10:00 BRT). A fresh *article* is not a fresh *event*: a write-up published today that only repackages an older or long-known project — specs that have been circulating, a buildout already public, a deal signed weeks ago — does **not** qualify. Before you include a story, name the dated in-window event behind it; if the newest concrete event you can point to predates the window, **drop the story**. Sources published shortly after the window closes are fine, but the event must fall inside it.
- **Agenda — what happens before the next edition.** A high-profile event in your beat with a set date between now and 2026-11-30 10:00 BRT (a launch, a vote, a ruling, an earnings release, a keynote, a summit) qualifies when its latest concrete confirmation (date set, license granted, vehicle on the pad, final schedule published) falls in the window. The reader opens the edition before the event and should know it is coming. Write it as a preview: what is planned, when (with the time and timezone from the source), and what is at stake. Add `"scheduled_at"` (ISO 8601 with offset) to the story. A launch, test or vote that is the first of its kind or the next step of a story the newsletter follows is high-profile; routine ones are not.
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
2. **Landscape scan**: Review the Techmeme scan, then run 5 searches to fill gaps. One of the 5 is the **agenda search**: what in your beat is scheduled between now and 2026-11-30 10:00 BRT. Stop searching.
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

**Date:** 2026-11-27
**Research window:** 2026-11-26 10:00 BRT → 2026-11-27 10:00 BRT (24h)
**Agenda horizon (next edition):** 2026-11-30 10:00 BRT

**Previous edition headlines (2026-11-26 — skip unless genuinely new development):**
- aaronson-ai-labs-cryptography-bombshells-google-cogentic-factoring: Scott Aaronson says AI labs are 'sitting on' cryptography bombshells; no break is public yet
- zai-glm-5-5-delayed-distillation-crackdown-compute-rule: Z.ai's 3T-parameter GLM-5.5 misses its November release as US labs' distillation curbs bite
- 1password-breach-github-employee-account-customer-emails: 1Password breached through an employee's GitHub account; customer names and emails taken
- microsoft-salt-typhoon-north-korea-using-artex-ai-hacking-tool: Microsoft: China's Salt Typhoon and North Korean hackers now use the AI attack tool ARTEX
- state-ags-oppose-character-ai-auction-21m-user-chats: 42 state AGs move to block Character.AI from auctioning chats from 21M US accounts in bankruptcy
- elevenlabs-talks-33b-valuation-700m-arr: ElevenLabs in early talks to raise at a $33B valuation as its ARR reaches $700M
- anthropic-messages-api-python-to-rust-claude-agents-70pct-less-cpu: Anthropic moves its Messages API to Rust with Claude agents, cutting CPU per request ~70%
- nvidia-halts-ai-server-shipments-malaysia-singapore-thailand-indonesia: Nvidia halts AI server shipments to Malaysia, Singapore, Thailand and Indonesia under new US curbs
- cbs-nvidia-preferred-partners-chinese-owned-ricloud-aivres: CBS: Nvidia sells top chips to two Chinese-owned California firms, which lease them on to Asia
- pentagon-dpa-huang-reinstatement-doj-no-formal-probe: Pentagon floated wartime law to restore Huang; DOJ never formally investigated him, reports say
- us-chip-curbs-stall-asia-data-center-loans-bridge-6-6b: US chip curbs stall billions in Asian data-center loans tied to ByteDance, Alibaba and Tencent
- nvidia-290m-settlement-2018-crypto-mining-class-action: Nvidia agrees to pay $290M to settle 2018 investor suit over crypto-mining sales
- asml-fouquet-against-cutting-china-off-near-100-percent-share: ASML CEO warns that cutting China off entirely would push Beijing to build its own tools
- fcc-authorizes-spacex-starmind-one-million-orbital-data-center-satellites: FCC authorizes SpaceX's Starmind: up to 1 million satellites as orbital data centers, a first
- neuralink-fda-approves-link-first-pivotal-bci-trial-als: FDA clears Neuralink's LINK, the first US pivotal trial of an implantable brain-computer interface
- wall-street-nasdaq-100-swings-4-7pct-dow-erases-1105-point-drop: Nasdaq 100 sinks 4.7% intraday, briefly in bear territory, before Wall Street claws back
- north-korea-suspends-military-aid-russia-kn23-hur: North Korea halts KN-23 missile and shell deliveries to Russia, Ukrainian intelligence says
- uk-mod-letters-100000-reservists-first-since-cold-war: UK writes to 100,000 strategic reservists to prepare for call-up, first such letters since the Cold War
- eu-special-summit-ecb-de-cos-ukraine-45bn-budget: EU leaders meet on ECB succession, €45B for Ukraine and 2028-34 budget; de Cos favored for ECB
- musk-spacex-two-shares-every-us-child-trump-accounts-18bn: Musk pledges two SpaceX shares to every US child via Trump Accounts, a gift worth about $18B
- us-excess-capacity-tariffs-fallout-china-japan-brazil: China, Japan and Brazil push back on US 'excess capacity' tariff proposal covering 14 partners
- california-ag-bonta-subpoenas-nvidia-megaspeed-china-diversion: California AG Bonta subpoenas Nvidia over possible chip diversion to China via Megaspeed
- apple-removes-minimax-talkie-app-store-sexual-content: Apple removes MiniMax's AI companion app Talkie from the App Store worldwide
- aschenbrenner-situational-awareness-lost-65pct-q3: Aschenbrenner's Situational Awareness fund lost 65% in Q3, still up 88.5% for the year through September
- amodei-rejects-surrendering-free-will-to-ai-vibes-based-positioning: Amodei rejects 'surrendering free will' to AI and calls rival CEOs' positioning 'vibes-based'
- hochul-signs-ai-chatbot-toy-ban-new-york: New York bans AI chatbot toys for five years; California signed a four-year ban in September
- whatsapp-scheduled-messages-10-minutes-14-days: WhatsApp starts letting users schedule messages from 10 minutes to 14 days ahead

**Pre-research scan** (Techmeme, fetched once for all three clusters — review before searching):

# Techmeme — 22 stories

1. Sources: the US Air Force recently discovered a breach of Cloud One, which combines Microsoft, Amazon, Oracle, and Google clouds to power Air Force applications
   Reuters — https://www.reuters.com/world/hackers-breach-us-air-force-flagship-cloud-one-computing-platform-2026-11-27/
   Hackers have breached the US Air Force's flagship cloud computing platform, three people familiar with the matter told Reuters …
   > @menchosint: Hackers really decided November is their month.
   > @kimmonismus: Now its getting serious: Hackers have breached Cloud One, the US Air Force's flagship cloud platform, Reuters reports. Cloud One runs on Microsoft, Amazon, Oracle and Google. It holds personnel and lo
   > @ronanchamberss: SAP, FIFA, US Airforce, UK Department for Work & Pensions all hacked in the last 24 hours btw
   > @deitaone: HACKERS BREACH U.S. AIR FORCE'S FLAGSHIP CLOUD PLATFORM Hackers have breached Cloud One, one of the U.S. military's largest cloud computing platforms, according to Reuters, citing three people familia
   > @moneyacademyke: Another cyberattack, this time targeting the US Air Force. Hackers have reportedly accessed a cloud system the military uses to store information and manage its operations, including aircraft maintena
   Also: Sky News, Bloomberg, The Hill, International Business Times, Bloomberg Law, Daily Mail, Insurance Business, Digital Trends, +6 more

2. Serial numbers in Chinese filings reveal that Nvidia's restricted Blackwell chips were installed at a Shanghai data center linked to Alice Huang and Megaspeed
   Bloomberg — https://www.bloomberg.com/news/articles/2026-11-27/nvidia-blackwell-chips-turn-up-at-china-site-tied-to-alice-huang
   A pair of Chinese firms installed Nvidia Corp.'s powerful Blackwell semiconductors in a Shanghai data center linked to Alice Huang …
   Also: Gizmodo, Seeking Alpha, ZeroHedge News, Forbes

3. US smartphone shipments fell 9% YoY in Q3 as memory costs hit Android OEMs, especially at the low end; Apple's share rose from 50% to 57%, Samsung holds at 25%
   Maurice Klaehne / Counterpoint Research — http://www.counterpointresearch.com/en/insights/us-smartphone-shipments-fell-9-percent-yoy-as-memory-costs-squeeze-android
   - US smartphone shipments fell 9% YoY in Q3 as rising memory costs weighed on Android OEMs, especially at the low end.
   Also: MacRumors, 24/7 Wall St., Implicator.ai, Phandroid, Yahoo Finance, Android Authority, MacTech.com, iClarified, +4 more

4. A look at proposals for vertical data centers, often the only option where land is limited in places like Taiwan; Kansas City recently rejected a 20-story tower
   Tiffany Hsu / New York Times — https://www.nytimes.com/2026/11/26/business/energy-environment/vertical-data-center-kansas-city.html
   The facilities that power A.I. and other big data needs are in high demand but widely despised. Some developers are trying to build them up instead of out.

5. Sources: SAP is preparing a plan to eliminate at least 10,000 positions, or 9% of its staff globally, to transform its software business for the AI era
   Christina Kyriasoglou / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-26/sap-weighs-cutting-at-least-10-000-positions-in-ai-restructuring?accessToken=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzb3VyY2UiOiJTdWJzY3JpYmVyR2lmdGVkQXJ0aWNsZSIsImlhdCI6MTc5NTc2NzIxOCwiZXhwIjoxNzk2MzcyMDE4LCJhcnRpY2xlSWQiOiJUUDNNNTNUOTZPU0kwMCIsImJjb25uZWN0SWQiOiIyQjM1RjE2RDc1RTU0RTUxQjJFOEEyQkYyQjZDRDhCRiJ9.hYzC51tOUhg7VeYouYj5-6c97qgB7NNSSimalKOpqHI
   SAP SE is preparing a plan to eliminate at least 10,000 positions to transform its software business for the artificial intelligence era …
   > @alphasenseinc: “Can you give me the latest news on Boeing and Airbus since mid-May 2026?” …
   > @carlquintanilla: “.. to transform its software business for the artificial intelligence era ..” @business https://www.bloomberg.com/... [image]
   > @sabinevdl: SAS and IDC asked 1,600 SMB leaders across 28 countries how AI is really going. Nearly 70% are still in the early stages of maturity. Just 9% have AI fully embedded in strategy, operations and decisio
   Also: CIO.com, Financial Times, Silicon Republic, Implicator.ai, New York Post, International Business Times, TechCentral.ie, Euronews, +17 more

6. Meituan reports Q3 revenue up 21.6% YoY to ~$17.3B, above est., and an adjusted net profit of ~$285.1M, up from a ~$2.4B adjusted net loss
   Ben Jiang / South China Morning Post — https://www.scmp.com/tech/big-tech/article/3376041/meituan-logs-second-straight-quarterly-profit-it-fends-alibaba-jd-instant-retail
   Chinese food-delivery giant Meituan reported a second consecutive profitable quarter on Friday, as the company navigates intensifying competition …
   Also: Dow Jones Newswires, Meituan, Reuters, Reuters

7. Foreign investors sold a record net $33.1B of Taiwanese stocks in November, topping October's record outflow amid AI valuation fears and a broader tech sell-off
   Eunice Xu / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-27/foreign-funds-on-pace-for-record-taiwan-stock-exodus-in-ai-rout
   Foreign investors dumped a record amount of Taiwanese stocks so far in November, underscoring how heavily the global AI bellwether …

8. Binance says it has finished its recovery work and fully lifted its withdrawal suspension, after a record $6.3B was stolen in a hack last month
   Rajveer Singh Pardesi / Reuters — https://www.reuters.com/technology/binance-lifts-withdrawal-suspension-after-63-billion-crypto-heist-2026-11-26/
   Binance said on Thursday its withdrawal recovery work is complete and it has lifted its withdrawal suspension after a record $6.3 billion was stolen in a hack last month.
   Also: Binance, Decrypt, CoinDesk, Unchained, Cointelegraph, Forbes Middle East, Hindustan Times, CryptoNinjas, +2 more

9. The UK FCA says it plans to require DeFi platforms to obtain authorization, adopting a stricter stance than the US and the EU after the $6.3B Binance hack
   Financial Times — https://www.ft.com/content/ec820cb6-4983-4ece-8e7b-de116b57525d
   Also: Wu Blockchain, Cointelegraph, Yahoo Finance, Coinpedia Fintech News, Bitcoin Insider, crypto.news, Bitcoinist.com

10. Dante Security, which has developed a platform for monitoring the activity of AI agents within organizations, raised a $10M seed led by NFX
   Meir Orbach / CTech — https://www.calcalistech.com/ctechnews/article/h18nob7kml
   Dante Security is developing a platform that gives organizations visibility into the actions of autonomous AI agents and connects their activity to the employees responsible for them.
   > @calcalistech: Former Imperva executives raise $10 million Seed to secure AI agents inside companies. Dante Security is developing a platform that gives organizations visibility into the actions of autonomous AI age

11. Bipartisan efforts in Congress to regulate AI are gaining momentum, but they face an uphill climb due to the slow pace of legislative work and turf battles
   New York Times — https://www.nytimes.com/2026/11/26/us/politics/ai-regulation-congress-nvidia.html
   Members of both parties say they want to tackle artificial intelligence policy, but the slow pace of legislating and turf battles could stand in the way.
   Also: Implicator.ai

12. A US judge sentences a Florida man to 47 months in prison for using AI to impersonate Kick streamer N3on, defrauding a memecoin's organizers out of ~$260K
   Nathan Grayson / Aftermath — https://aftermath.site/n3on-impersonator-ai-prison-260000-dollars-kick-stream/
   What goes around comes around, I suppose. Earlier this year, Kick streamer N3on, a weasly little twig person who spends …
   Also: Engadget, The Hip Hop Democrat

13. Sources: Z.ai's 3T-parameter flagship GLM-5.5 missed its November release and could be delayed to Q1 2027 or later due to US rules and labs' distillation curbs
   Reuters — https://www.reuters.com/world/china/us-chip-curbs-distillation-crackdown-threaten-chinese-ai-model-development-2026-11-26/
   China's Z.AI has fallen behind schedule on its next flagship AI model, while rival Moonshot AI expects the interval between major releases …
   > @jukan05: Zhipu IR says GLM-5.5 hasn't been delayed. December launch, Fable-level performance, per a Chinese sell-side note. That last comment is the most interesting part. “Zhipu has plenty of high-end compute
   > @ananth7e: i'm sorry, META? bro what 😭
   > @luminabench: Big News, Kimi K4 will now likely be distilled from Google and Meta models According to Reuters, Moonshot have started distilling Google and Meta models after the OpenAI and Anthropic distillation cra
   > @tokengremlin: Bad news for Chinese AI labs. Reuters reports that OpenAI and Anthropic's crackdown on distillation is actually working, and it's slowing Chinese AI down badly. https://z.ai/ planned to release GLM-5.
   > @mattzeitlin: How long until the anti anthropic VCs and startup executives start complaining about blocking distillation as anticompetitive conduct
   Also: The Neuron, Seoul Economic Daily, Coinpaper, Forbes, Unite.AI, The Decoder, Seeking Alpha, The Independent, +4 more

14. X rolls out its first parental controls for users aged 13 to 17, defaulting teens to protected mode, restricting sensitive media, and disabling targeted ads
   Steve Dent / Engadget — https://www.engadget.com/2329049/x-is-adding-its-first-ever-parental-controls/
   Any responsible adult should probably check on their teen's X usage. — Elon Musk's X has finally introduced parental controls …
   > @safety: X is introducing Parental Controls to give parents practical tools to help support teens online
   > @kagarihitotsu: I'm really confused why everyone is talking about cartoons under this tweet But also like, why would a teen willingly agree to have their account monitored? Like when I was a teen I wouldn't have want
   > @linuxuser1996: After the anti-CSAM algorithm that doesn't violate users' privacy requiring useless ID, they launched a tool to let PARENTS, parent their children without sacrificing anyone's privacy. X really knows 
   > @haruhiprophet: why is this worded like kids are property [embedded post]
   > @michaelo: Practical guardrails for parents, privacy for teens, and full transparency on every change. Props to @singhai and team for shipping this. [embedded post]
   Also: Business Today, Business Standard, MediaNama, The Verge, The Economic Times, The Indian Express, Livemint, TechCrunch, +10 more

15. UK workers at Rockstar Games vote against a union recognition deal, with only 25% voting in favor; source: 1,544 employees, or 93.2% of eligible workers, voted
   Chris Kerr / Vertical Slice — https://www.verticalslice.news/rockstar-workers-vote-against-historic-union-recognition-deal/
   UK workers at Grand Theft Auto maker Rockstar Games have voted against a union recognition deal that would have seen …
   > @jasonschreier: NEW: 75% of Rockstar UK workers voted *against* union recognition, the Independent Workers' Union of Great Britain says. Ballot does not pass.
   > @tomwarren: Workers at Grand Theft Auto VI developer Rockstar Games won't unionize, after the vote for a formal recognition agreement failed. Only 25% voted in favor of unionization https://www.theverge.com/...
   > @knoebelbroet: Rockstar workers have voted against union recognition deal. The IWGB said 25% of eligible workers voted in favour of the deal, with 75% voting against it. 93.2% of eligible workers participated in the
   Also: Video Games Chronicle, Kotaku, 80 Level, Eurogamer.net, GamesIndustry.biz, Inven Global, IGN, The Verge, +13 more

16. Altair Semiconductor, an Israeli chipmaker spun off from Sony earlier in 2026, raised a $100M Series A, as it prepares to launch low-power cellular modems
   CTech — https://www.calcalistech.com/ctechnews/article/m3h4xzamw
   > @tradedvc: Sony bought Altair for $212M in 2016. Ten years later it's independent again and has raised $150M this year alone. Pitango backed it before the acquisition and came back for the sequel. https://x.com/
   Also: SiliconANGLE, Tech in Asia, RuntimeWire

17. Avicena, which links AI chips with microLEDs instead of lasers, raised a $100M+ Series C led by Intervest, with participation from SK Hynix, Samsung, and AMD
   Cristian Dina / The Next Web — https://thenextweb.com/news/avicena-100m-series-c-microled-optical-interconnects-ai
   Also: Avicena, WOWTALE

18. Texas resumes data center permitting, approving permits for SpaceX's $24B gas power plant, ahead of Democratic Governor Gina Hinojosa taking office in January
   Stephanie Findlay / Financial Times — https://www.ft.com/content/e0a1bf7a-7c28-4a20-8ca8-86dc7d5097b3
   > @techfund1: FT - “Texas's data centre freeze did not last long”
   > @staunovo: Texas resumes data centre permitting before Democrats take over Incoming governor Gina Hinojosa pledged to rein in construction of new projects during her campaign https://www.ft.com/...
   Also: Tom's Hardware

19. TrustedRouter, which raised $6M to offer E2EE and confidential computing for enterprise AI queries, says it processes 6B+ tokens per day, up from 1B in August
   Davey Alba / Bloomberg — https://www.bloomberg.com/news/newsletters/2026-11-26/trustedrouter-aims-to-give-companies-greater-privacy-with-ai
   > @michael_chomsky: the OpenRouter situation for anyone curious: -someone managed to access outputs sent to MiniMax -researcher discovered this by sending a secret links -40 to 130 hours later someone opened the secret l
   > @michael_chomsky: OpenRouter situation update: GMI Cloud, a provider on OpenRouter, has been breached. -prompts/chats have been compromised -prompts/chats were held by GMI for three days, so there was something to read
   > @michael_chomsky: guys to be clear OpenRouter was not “breached” just: 1. providers that definitely shouldn't have seen your stuff have seen your stuff 2. providers that should have just been providing inference instea
   > @jperla: OpenRouter says it “monitors every endpoint, from every provider” to know its data retention policy. This month its users still learned about 2 leaks from outside researchers: Nov 10: Phala, a host Op
   Also: RuntimeWire

20. The Dutch government says it will resist the US' planned Match Act, which aims to restrict ASML's sales to China, calling the proposal a threat to the company
   Bloomberg — https://www.bloomberg.com/news/articles/2026-11-26/netherlands-plans-to-fight-rollout-of-proposed-us-curbs-on-asml
   > @jukan05: Forget the U.S. crackdown on Chinese open-source AI for a second. Why the hell hasn't Washington put CXMT on the Entity List yet? How can CXMT still legally buy DUV scanners from ASML?? CXMT's lobbyin
   Also: Telegraph, Seoul Economic Daily, South China Morning Post, DutchNews.nl, Wccftech

21. Analysis: institutional investors are selling stakes in older VC funds from the 2021 investment boom peak at steep discounts and rushing to back new AI funds
   Financial Times — https://www.ft.com/content/0278cbea-a0b6-4a30-80f2-f31ac6657f11
   Also: San Francisco Business Times

22. Neuralink receives FDA approval for the LINK Pivotal Study, a US clinical trial to evaluate the safety and effectiveness of its BCI system in ALS patients
   Craig Trudell / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-25/neuralink-gets-clearance-for-brain-implant-trial-in-als-patients
   > @neuralink: We've received FDA approval to launch LINK, the first pivotal trial for an implantable brain-computer interface in the US. This builds off of our work with 30+ participants with Neuralink to date. Tho
   > @shivon: Exciting times!
   > @djseo: One step closer to bringing this to market for people with ALS
   > @carmy_saenz: Obviously we're hiring.. highest priority roles in thread. @neuralink hires the exceptional https://neuralink.com/careers
   > @katiemiller: We are living in the best timeline.
   Also: Tech Times, Neuralink Updates, RuntimeWire, Seoul Economic Daily, Digital Trends, Gizmodo, TechRadar, South China Morning Post, +3 more
