# Research — News Cluster

Search for news **events that occurred** between **2026-11-27 10:00 BRT** and **2026-11-30 10:00 BRT** (a 72-hour window). Produce a JSON file of verified stories with sources. An event belongs in this window if it *happened* during it — announcements, launches, deals, incidents. Articles covering the event may be published slightly after the window closes; that's fine as a source, but the underlying event must fall within it. One exception, the **agenda**: an event scheduled to happen before the next edition goes out (2026-12-01 10:00 BRT) — see the Agenda rule below.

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
- **Recency — the *event*, not the article.** The underlying event (announcement, launch, deal, signing, incident) must have *happened* within the window (2026-11-27 10:00 BRT to 2026-11-30 10:00 BRT). A fresh *article* is not a fresh *event*: a write-up published today that only repackages an older or long-known project — specs that have been circulating, a buildout already public, a deal signed weeks ago — does **not** qualify. Before you include a story, name the dated in-window event behind it; if the newest concrete event you can point to predates the window, **drop the story**. Sources published shortly after the window closes are fine, but the event must fall inside it.
- **Agenda — what happens before the next edition.** A high-profile event in your beat with a set date between now and 2026-12-01 10:00 BRT (a launch, a vote, a ruling, an earnings release, a keynote, a summit) qualifies when its latest concrete confirmation (date set, license granted, vehicle on the pad, final schedule published) falls in the window. The reader opens the edition before the event and should know it is coming. Write it as a preview: what is planned, when (with the time and timezone from the source), and what is at stake. Add `"scheduled_at"` (ISO 8601 with offset) to the story. A launch, test or vote that is the first of its kind or the next step of a story the newsletter follows is high-profile; routine ones are not.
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
2. **Landscape scan**: Review the Techmeme scan, then run 5 searches to fill gaps. One of the 5 is the **agenda search**: what in your beat is scheduled between now and 2026-12-01 10:00 BRT. Stop searching.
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

**Date:** 2026-11-30
**Research window:** 2026-11-27 10:00 BRT → 2026-11-30 10:00 BRT (72h)
**Agenda horizon (next edition):** 2026-12-01 10:00 BRT

**Previous edition headlines (2026-11-27 — skip unless genuinely new development):**
- us-air-force-cloud-one-breach-control-plane-cyber-command: Hackers breach US Air Force's Cloud One, built on Microsoft, Amazon, Oracle and Google clouds
- sap-weighs-10000-job-cuts-ai-restructuring: SAP prepares to cut at least 10,000 jobs, about 9% of staff, to rebuild around AI
- gpt-6-astra-quantum-gravity-paper-physicists-push-back-altman: Physicists reject GPT-6 Astra-assisted quantum gravity claim as Altman praises its author
- senacon-orders-google-expand-ads-transparency-brazil: Brazil's consumer agency orders Google to open its ad transparency data within 10 days
- rockstar-uk-workers-reject-union-recognition-75pct: Rockstar's UK staff vote 75% against union recognition days after GTA VI launch
- meituan-q3-2026-profit-revenue-up-21-6pct: Meituan swings to a Q3 profit of 2.1B yuan after an 18.6B loss a year earlier
- sber-gigachat-4-708b-open-weights-mit: Sber releases GigaChat 4, a 708B-parameter open-weight model under MIT, at AI Journey
- nvidia-blackwell-gb300-rack-shanghai-site-alice-huang-megaspeed: Nvidia Blackwell GB300 rack turns up at Shanghai data center tied to Alice Huang, filings show
- altair-semiconductor-100m-series-a-sony-spinoff-5g-modem: Sony spin-off Altair Semiconductor raises $100M to mass-produce a low-power 5G modem for AI wearables
- us-smartphone-shipments-fall-9pct-memory-costs-apple-57pct: Memory squeeze hits phones: US smartphone shipments fall 9% in Q3; Apple's share jumps to 57%
- samsung-robotics-team-unmanned-chip-fabs-2028-mna-team: Samsung forms a robotics team to automate its chip fabs from 2028 and a new M&A unit
- donghae-gs-ai-data-center-2-4gw-groundbreaking-nov-28: Agenda: GS breaks ground Nov 28 on Donghae AI data center, planned at 2.4 GW, Asia's largest
- hackers-breach-us-air-force-cloud-one-platform: Hackers breached the US Air Force's Cloud One platform; Cyber Command called in, Reuters says
- houthi-strike-aramco-jazan-refinery-brent-98: Houthi strike halts part of Aramco's Jazan refinery, kills a worker; Brent climbs toward $98
- eu-summit-de-cos-ecb-budget-ukraine-loan-stall: EU leaders pick de Cos to run the ECB but fail on the 2028-34 budget and €45B Ukraine loan
- zelensky-bbc-trump-putin-friend-patriot-delays: Zelensky tells BBC Trump's 'my friend' line on Putin is strange and US Patriot delays cost lives
- altria-weighs-cash-bid-imperial-brands-japan-tobacco: Marlboro maker Altria weighs all-cash bid for Imperial Brands, with Japan Tobacco eyeing a split
- spain-snap-election-nov-29-pp-vox-majority-polls: Spain votes Sunday in snap election; polls point to a PP-Vox majority over Sánchez
- rheinmetall-italians-killed-kuwait-drone-attack-iran-denies: Two Italian Rheinmetall technicians killed in drone attack on Kuwait; Iran denies involvement
- trump-demands-probe-gdp-revision-bea-midterms: Trump demands a probe of the US Q3 GDP revision, calling the figures 'fake' without evidence
- take-two-github-takedown-gta6-pc-port-leonida: Take-Two has GitHub pull 3,007 repositories tied to Leonida, an unofficial GTA 6 PC port
- fifa-confirms-cyberattack-personal-business-data: FIFA confirms hackers accessed a limited set of its personal and business information
- uk-dwp-cyber-incident-pensions-benefits-offline: UK Department for Work and Pensions takes online services offline after a cyber incident
- argentina-congress-final-approval-central-bank-reform-milei: Argentina's Congress gives final approval to Milei's reform barring the central bank from funding the state
- hera-dimorphos-dart-impact-crater-first-images: ESA's Hera shows the stadium-sized crater NASA's DART left on asteroid Dimorphos
- binance-lifts-withdrawal-suspension-uk-fca-defi-authorization: Binance lifts its withdrawal suspension after the $6.3B hack as the UK FCA moves to license DeFi
- x-first-parental-controls-teens-13-17: X rolls out its first parental controls for teens aged 13 to 17
- avicena-100m-series-c-microled-ai-chip-interconnect: Avicena raises $100M+ to link AI chips with microLEDs instead of lasers
- texas-resumes-data-center-permits-spacex-24b-gas-plant: Texas resumes data-center permitting, approving SpaceX's $24B gas plant before a new governor takes office
- dutch-government-resists-us-match-act-asml-china: Dutch government says it will fight the US Match Act, which would restrict ASML's sales to China

**Pre-research scan** (Techmeme, fetched once for all three clusters — review before searching):

# Techmeme — 29 stories

1. Twenty-one prominent cryptographers form the Cryptography Incident Review Group amid rumors of AI lab breakthroughs; Anthropic's Steve Weis announced its launch
   Greg Otto / CyberScoop — https://cyberscoop.com/cryptography-incident-review-group-ai-encryption-rumors/
   Cryptography Incident Review Group's launch follows online speculation about possible AI advances in encryption, though no public evidence has confirmed a practical break.
   > @andrewcurran_: Anthropic has made a major breakthrough in theoretical cryptanalysis.
   > @sweis: Cryptography Incident Review Group https://cirg.org/
   > @vinod_mit: There's lately been a steady stream of speculation on social media about AI labs breaking cryptography. Some are blown up, others flat out wrong. Let's instead step back and think about what we should
   > @franzbruckhoff: Just came off a call. There are still rumors that one of the frontier AI labs cracked 2048-bit RSA. Here are 10 ways how you can prepare, just in case you prefer to be paranoid: 1) Replace all your RS
   > @elonmusk: @franzbruckhoff I've heard this from a few people
   Also: SiliconANGLE, New York Post, Unchained, Semafor, CoinDesk, Silicon Republic, RuntimeWire, Fortune, +12 more

2. A cryptographer says he “obtained a copy of the cryptanalytic result that Anthropic plans to publish this week” and “the result does not concern RSA”
   Nadim Kobeissi / @kaepora — https://x.com/kaepora/status/2127356379153211694
   I've obtained a copy of the cryptanalytic result that Anthropic plans to publish this week. Yes, there is a result. Yes, it's very significant. Perhaps uncharacteristically, and as much as I would hon
   > @kaepora: In order to help defuse economic uncertainty, which I think is a responsible thing to do, I will further disclose that I do not believe that this result affects major cryptocurrencies like Bitcoin or 
   > @kyrannio: In 24 hours, a report may be coming from Anthropic if this is to be believed. Nadim mentions..."I will say that the result does not concern RSA; I think it's okay to defuse that rumor since it was sil
   > @himanshustwts: “I will say that the result does not concern RSA; I think it's okay to defuse that rumor since it was silly to begin with.” Okay, let's believe this. ANT will be publishing the report in 24hrs or by E
   > @mert: every cryptographer on the planet is tweeting like NFT projects in 2021 top soon for ai doom
   > @0x4d31: > “I will say that the result does not concern RSA; I think it's okay to defuse that rumor since it was silly to begin with.”

3. AWS unveils AI-native document, spreadsheet, and presentation apps in AWS Quick, launching in preview in December and January, taking on Microsoft and Google
   Todd Bishop / GeekWire — https://www.geekwire.com/2026/amazon-takes-on-microsoft-365-and-google-docs-with-its-own-ai-native-docs-spreadsheets-and-slides/
   LAS VEGAS — Amazon Web Services is pushing further than ever into the everyday software of office work, unveiling its own AI-native documents …
   > @rpkinvestor: Everyone will play in everyone else's sandbox now. [embedded post]
   Also: About Amazon, Bloomberg, Implicator.ai, Business Standard, Artificial Lawyer, Digital Trends, CNBC, Motley Fool, +4 more

4. Google says it is “significantly expanding” SMS verification from December 1 to let users directly resolve automated account suspensions, after a viral incident
   Abner Li / 9to5Google — https://9to5google.com/2026/11/29/google-account-suspensions-sms/
   Over the weekend, there was a viral instance of someone's Google Account being suspended, and the company detailed …
   > @newsfromgoogle: Your emails, photos, and memories live in your Google account, and we know how much you rely on them. We've seen the concerns about Google account suspensions, and we wanted to explain a little bit ab
   > @itsnoahd: Sigh... my google account got banned.
   > @complex_maths: I've been a Gmail user for close to twenty years, and a Google user almost since its inception. This shit absolutely terrifies me about using Gemini and the Family Sharing aspects of the plan(s). Gett
   > @itsnoahd: Update on this: This account has since been unbanned and I am back in action. I did not expect so many people to see this. And as such context is required. Over the past few weeks I've been in contact
   > @sundarpichai: Thank you for raising this. Confirming it was automated account security signals, not Antigravity usage, that caused this temporary account lockdown. Glad it's resolved. But we are already looking at 
   Also: TechRadar, Digit, The Economic Times, Moneycontrol, Digital Trends, Android Authority, RuntimeWire

5. Memo: Marco Rubio tells US diplomats to push back against foreign concerns over the 2018 CLOUD Act, which lets the US seek info from US-based companies abroad
   Raphael Satter / Reuters — https://www.reuters.com/legal/litigation/rubio-tells-diplomats-defend-us-data-access-law-concern-over-american-reach-2026-11-30/
   Secretary of State Marco Rubio has told diplomats to push back against foreign concerns over a US law that allows officials …
   Also: The Independent

6. Jensen Huang is set to testify about Alice Huang and Nvidia's China sales at closed-door House hearings on Tuesday and a public Senate hearing on Thursday
   Financial Times — https://www.ft.com/content/ceb9b791-b771-44d5-9b79-39f11c67af47
   Chief executive will be grilled by Congress about alleged affair with Chinese spy and China obtaining company's advanced AI chips
   > @katiadoyl: Jensen Huang has never testified publicly before Congress. This week he'll face three House panels behind closed doors on Tuesday, and testify publicly before Senate Banking on Thursday. Here's who's 
   Also: The Guardian, Washington Post, Salesforce Ben, Business Today

7. A potential SpaceX-Tesla merger will likely face scrutiny in the EU and China, a major Tesla market where SpaceX's military contractor status may raise concerns
   Wall Street Journal — https://www.wsj.com/business/deals/spacex-and-tesla-close-in-on-merger-to-consolidate-musks-empire-3c294f3e?st=YjRsD4
   The deal, which would be the biggest ever, could come before the end of the year — SpaceX and Tesla are getting closer …
   > @alisvolatprop12: SpaceX and Tesla are getting closer to striking a deal that would consolidate Elon Musk's business empire and rank as the largest corporate tie-up of all time https://www.wsj.com/...
   > @eddiemac3356: Two drunks holding each other up. $TSLA $SPCX https://www.wsj.com/...
   > @teslazoa: Merger talks between Tesla and SpaceX are progressing. According to The Wall Street Journal (WSJ), the two companies are negotiating the share exchange ratio, aiming to reach a merger agreement before
   > @tslaming: MERGER NEWS 🗞️ SpaceX and Tesla are moving closer to a merger, and people in the talks had hoped to agree on a deal by this Thursday, the day of Tesla's annual meeting, per WSJ 🔥 The biggest open piec
   Also: Barron's Online, Wall Street Journal, Cointelegraph, Digital Trends, ZeroHedge News, Forbes, 24/7 Wall St., Coinpedia Fintech News, +3 more

8. A UK court sentences Beau-Jack Mensforth, a leader of cybercrime group The Com, to 14.5 years after he pled guilty to blackmail, sharing CSAM, and more
   Sergiu Gatlan / BleepingComputer — https://www.bleepingcomputer.com/news/security/com-group-leader-gets-145-years-for-blackmailing-young-girls/
   One of the leaders of “The Com,” an online cybercrime collective that targets children and teenagers, has been sentenced to 14 …
   Also: cps.gov.uk, ITV News, BBC

9. A profile of Neuralink, which raised a reported $1.3B and implanted ~30 people, with 40K pending applications, as it aims to develop general-purpose implants
   Ashlee Vance / LIFE Magazine — https://new.life.com/stories-details/neuralink-noland-arbaugh-cover-story
   A 2016 accident left Noland Arbaugh as a quadriplegic, paralyzed from the neck down. In 2024, he became the first patient …
   > @ashleevance: My cover story for @LIFE includes the @djseo working at @neuralink origin story. And it's a good one. Nothing like a cryptic email from @elonmusk. It's been fascinating to follow DJ over the last few 
   > @ashleevance: I've spent a decade covering @neuralink, including dozens of visits to the company and hundreds of hours with the patients. This is my 10,000-word feature story on Neuralink and what it means for The 
   > @ashleevance: Major milestone for @neuralink here. If you want to read about the decade of work that this took, do we ever have the story for you. I wrote 10,000 words on the whole Neuralink journey. https://new.li
   > @firesidealpha: Neuralink origin story Follow-up to Ex-Tesla President Jon McNeill's anecdote on how Elon Musk thought up the idea in the back of a Model S while traveling in Hong Kong On the spot, Elon told his assi
   > @jamescham: Full of great details about DJ and BCI that I've been wondering about for a decade! Thanks to Ashlee for writing this.

10. The AI data center boom in Abilene, Texas, has drawn thousands of construction workers while local homebuilders and contractors struggle to retain skilled labor
   Jonathan Vanian / CNBC — https://www.cnbc.com/2026/11/28/ai-data-center-construction-worker-shortage-texas.html
   President Donald Trump said last week that American companies will face a “tremendous tax” for building data centers outside of the U.S.

11. A look at Amazon's decade-long push to develop and rent out its AI chips, as it prepares to sell them directly by 2027 in a business that could reach $100B
   Matt Day / Bloomberg — https://www.bloomberg.com/news/features/2026-11-29/amazon-s-ai-chip-ambitions-set-it-on-a-course-to-compete-with-nvidia
   The cloud-computing giant is gearing up to sell chips to other companies but must persuade them its silicon is good enough.
   > @edzitron: Wow cool. Anyway how would that work? Who would buy them and where would they be installed? We already have billions of dollars worth of chips sitting in warehouses. Ah who cares [embedded post]
   Also: 24/7 Wall St., Semafor, The Motley Fool

12. South Korea's President Lee defends state support for the chip industry after the US cited chip oversupply risks and warned tariffs could rise from 15% to 25%
   Yi Whan-woo / The Korea Times — https://www.koreatimes.co.kr/amp/southkorea/politics/20261129/president-defends-state-backing-for-chip-industry-against-us-tariff-scheme
   President Lee Jae Myung defended a greater government role in industrial development on Sunday, after the United States cited Korea's plans …
   Also: Korea JoongAng Daily, South China Morning Post, The Korea Times, The Chosun Daily

13. Belfort Labs launches Bel-0, the first LLM powered by fully homomorphic encryption to enable E2EE queries, in research preview, running at two words per second
   Andy Greenberg / Wired — https://www.wired.com/story/bel-zero-end-to-end-encrypted-llm-research-preview/
   Bel-0, the first large language model to offer so-called fully homomorphic encryption, is comically slow and has limited capabilities.
   Also: Bel by Belfort, Bel by Belfort, RuntimeWire

14. Democrats plan to target the Grantor Retained Annuity Trusts tax loophole; analysis: Elon Musk, Jensen Huang, and others put a combined $20B of shares in GRATs
   Financial Times — https://www.ft.com/content/725ecfa0-e894-449c-816d-180cb0e1b408?accessToken=zwAAAaIoYq-pkc9yXs-g6JREnNOBbRgMsOG0CA.MEQCIHE52veZF9y-tNtOD2vK4hGE5f7R0Pdyo9f1-zAlEQcAAiBmJNXzV20NNqeSxzGfUeYGSILWhLaDolGemBeMHDuV4g&sharetype=gift&token=cf8ed409-3350-45e6-bfeb-1c2245d06330
   Jensen Huang, Elon Musk, Satya Nadella and Lisa Su have all used the ‘grantor retained annuity trusts’ that could be shut down
   > @zliscow: Nice @FT piece on good efforts by @RonWyden to end a bad loophole used by the rich to avoid taxes. Good explainer of how GRATs work too. https://www.ft.com/...
   Also: Seoul Economic Daily

15. Meta agrees to overhaul its reporting and appeals systems on Facebook and Instagram in the EU, avoiding DSA fines; the EU calls the changes “faster and clearer”
   Foo Yun Chee / Reuters — https://www.reuters.com/business/meta-makes-it-easier-report-illegal-content-avoids-eu-tech-fine-2026-11-30/
   > @hennavirkkunen: Today, we have accepted Meta's commitments to simplify the tools for reporting illegal content and challenging content moderation decisions on Facebook and Instagram, as required by the DSA. https://e
   Also: Bloomberg, Politico, Dow Jones Newswires, European Commission, Macau Business

16. UK-based quantum error correction startup Riverlane raised a $140M Series D led by Planet First at a $1.2B+ valuation, taking its total funding to $250M+
   Mike Wheatley / SiliconANGLE — https://siliconangle.com/2026/11/30/riverlane-joins-the-quantum-unicorn-club-with-140m-in-funding-at-a-1-2b-valuation/
   Also: Reuters, FinSMEs, Tech.eu, GamesBeat, UKTN, Finimize, BusinessCloud, Tech Funding News, +1 more

17. Analysis: Japan overtakes the US in cyberattacks per capita amid a surge in AI-assisted attacks, with 600M+ personal records potentially breached this year
   Financial Times — https://www.ft.com/content/5928d2f1-b351-420e-a871-ec6f178ed084
   Also: Infosecurity

18. Savills and CompStak: AI companies accounted for 8%+ of new Manhattan office leasing in H1 2026, as the city's market is on track for its best year since 2000
   Jane Margolies / New York Times — https://www.nytimes.com/2026/11/28/business/ai-offices-nyc-perplexity.html?unlocked_article_code=1
   > @pauldemko: “The city's Economic Development Corporation counted more than 2,000 A.I. startups in New York last year. Those companies have leased over 6 million square feet.” https://www.nytimes.com/...

19. UAE-based fintech Ziina raised $52M led by Altos and Spice Expeditions at a $500M+ valuation to fund a Middle East expansion and new banking product launches
   Matthew Martin / Semafor — https://www.semafor.com/article/11/30/2026/uae-fintech-ziina-raises-52-million-in-silicon-valley-vc-led-round
   Also: FinTech Global, FinSMEs, Forbes Middle East, Wamda, The SaaS News

20. Sources: Mercor has been in talks with Chinese AI companies to gauge demand for its AI training data and services, ahead of plans to open an Asia office in 2027
   Juro Osawa / The Information — https://www.theinformation.com/articles/mercor-plans-asia-expansion-demand-ai-training-data-grows
   > @trentkrupp: China is a tough nut to crack: 1) Chinese data export rules and US EO 14177, 2024 PADFAA, and the 2019 NDAA make data hard to export. 2) Chinese data spend lags US Frontier market. With that said, adv

21. Arizona-based chipmaker Microchip Technology plans to spin off its data center unit as PMC Solutions, which will begin operating in April ahead of a planned IPO
   Kelcee Griffis / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-29/microchip-technology-to-spin-off-list-data-center-focused-unit
   Also: Seeking Alpha

22. AI-driven corporate spending on software, alongside data center construction, is boosting UK business investment, ending stagnation since the 2016 Brexit vote
   Financial Times — https://www.ft.com/content/1c6c31d9-8d0f-41bb-87d7-0d86bd04bae3?accessToken=zwAAAaImT7gFkc8cbDHZjQ9Bu9OH1w2GvQS64w.MEQCIAsuTEZaMpvNgxaVmn-2qvNZsHdSi283qhUKULmtmeMiAiAcrKXBsSWQWmGABn3lFINJKDlzGBG_l5msXQ1PuU4rmA&sharetype=gift&token=0c59b2c4-1278-4d0d-acdf-590f9f3a2848

23. Indian AI coding startup Rocket will shut down on December 31, saying its CEO's illness led investors to cancel a round; a report cites revenue discrepancies
   Jagmeet Singh / TechCrunch — https://techcrunch.com/2026/11/29/rocket-an-indian-rival-to-lovable-and-replit-is-shutting-down/
   > @malay4product: This is a massive lesson for every start-up founder in the country. Rocket, earlier called DhiWise, is a startup from Surat. It was started in 2021 by Vishal Virani, Rahul Shingala and Deepak Dhanak. 
   > @kaizen0x194: Isn't ARR one of the simplest things to verify in a subscription business? So how does a company reportedly tell investors it's doing $60M ARR, only for due diligence to find single-digit millions? Wh
   > @debug_mode: @chandrarsrikant Once I met founder and team and I sensed full of fake people
   > @ilavanyajain: i know two more companies under the same investor's portfolio, coincidentally operating in the same market which are faking their revenue and/or are in the brink of their collapse and/or eyeing for an
   > @nischalshetty: Unfortunate to see such new age startups shut down. It's weird that many celebrate the shut down of startups. If we want the country to progress, each of us should help Indian startups to succeed. Nee
   Also: Inc42, AIM

24. SpaceX denies a WaPo report that Iran used Starlink against US forces; the Pentagon disputes one element but does not address whether Iran used the service
   Luke Fountain / CNBC — https://www.cnbc.com/2026/11/29/elon-musk-spacex-starlink-iran-us-military.html
   > @spacex: This “story” is patently false. The same week Iran threatens Starlink, having previously declared SpaceX and Starlink as military targets, the Washington Post publishes this grossly inaccurate story. 
   > @seanparnellasw: The Department has no record of any Central Command report to the Office of the Secretary of War on this subject. We informed the Washington Post of this fact, but they published anyway.
   > @cbsnews: President Trump on Sunday responded to a report alleging Iran used Starlink in attacks against the U.S. earlier this year. “It's possible that they would,” the president told reporters. “And we have a
   > @firesidealpha: President Trump reveals it's possible Iran accessed Starlink at the start of the war, but the US has more access than anybody Q: “Sir, do you have any comment on the reports that Iran may have accesse
   > @chesschick01: Legacy media is the enemy of the people.
   Also: Business Today, Forbes, Washingtonian, Reuters, Dean Blundell, Business Insider, HuffPost, France 24, +13 more

25. A look at curbs on smart glasses like Meta's, from Australian and Utah schools to UK and New York courts, cinemas, and pools, as some countries consider bans
   Matt Burgess / Wired — https://www.wired.com/story/a-complete-guide-to-the-global-crackdown-on-meta-smart-glasses/
   > @ravenzech2: You know that thing that women said would happen? It's happening. Colour me surprised. The glasses should be banned except for people with visual disabilities and should only be available with a scrip
   > @audrianacb: Good. Now make them illegal to manufacture.
   > @oeufs_brouilles: @WIRED I assume anybody wearing these glasses is a sex offender
   > @whatapityonyou: Honestly these things should just be illegal
   > @pizu: Glasshole? 🥸 Glasshole. cc @Meta https://www.wired.com/...
   Also: 9to5Mac, BBC, Mirror, Seoul Economic Daily, Reuters

26. Internal OpenAI doc: ~15% of ChatGPT chats seek life advice, of which ~50% concern “interpersonal challenges”, and relationship advice can inflame user emotions
   Kashmir Hill / New York Times — https://www.nytimes.com/2026/11/29/technology/ai-dating-chatgpt-claude.html?unlocked_article_code=1.UFE.fMTh.OXH-0n8IJ9h1&smid=nytcore-ios-share
   > @taylorlorenz: As always @kashhill has written a banger story https://www.nytimes.com/...
   > @kashhill: Some people should include links with their threads full of screenshots https://www.nytimes.com/... [embedded post]
   > @jobescape_ai: AI is rewriting every job. Don't get left behind. Jobescape builds you a personalized plan to master Claude and real AI workflows — no tech background needed. Take the free quiz, learn by doing, earn 
   Also: Tom's Guide, XDA Developers, TechCrunch, Lawyers, Guns & Money

27. Sources: Nvidia asks neoclouds for lists of their customers and each one's capacity needs before allocating chips, and can pull chips if a data center runs late
   The Information — https://www.theinformation.com/articles/unpacking-mystery-getting-chip-allocation-nvidia
   > @benbajarin: Welcome to supply chain 101. [embedded post]
   > @jessicalessin: How Nvidia ACTUALLY allocates its chips. @_pheebini @QianerLiu for AI Infrastructure. https://www.theinformation.com/ ...
   Also: Semiconductor Engineering, American Prospect, Tech in Asia, Motley Fool

28. Leopold Aschenbrenner's leaked Q3 letter goes viral: Gavin Baker praises it while Musk and others doubt its timelines, its claim that AI erases moats, and more
   Truman Dickerson / Business Insider — https://www.businessinsider.com/leopold-aschenbrenner-investor-letter-reaction-tech-investors-elon-musk-2026-11
   > @cullenroche: I liked the Leopold letter, but I am struck by the dispersion in views/reactions here. 1) All investment bubbles are ultimately an asset-liability mismatch - firms fund short-term cash flows from long
   > @txmctrades: Call me crazy but I don't give a single shit what this guy, whose fund blew up multiple times in one year and who laughs like an inbred chungus, is predicting about the future. Can find more alpha in 
   > @elonmusk: In my interactions with Leopold, he seems like a nice guy fwiw. Leopold is right that all human activity will be vastly exceeded by super intelligence and robots, but the exact timing of investment de
   > @aviancapital: Someone said “normies can't fathom the stuff SALP has done with 50k/day in tokens” I asked what they have done with 50k/day to be explained to a normie like me I was met with “read the document” (crim
   > @lithos_graphein: The irony: Situational Awareness's letter calling time on ASML is dated Nov 24, days before I published Lithography War explaining how the Litho Monopoly game actually works. AI won't break ASML's mon
   Also: Coinpedia Fintech News, Business Insider, Key Context, Refine, RuntimeWire, CTech, i10X News, Global Equity Briefing, +2 more

29. Substack's revenue growth slows and 2026 saw its CFO, product lead, and more exit; Beehiiv investor note: Beehiiv missed Q3 sales target and sign-ups fell 20%+
   Wall Street Journal — https://www.wsj.com/business/media/the-newsletter-bonanza-is-slowing-down-32a8ba0a?st=axDDCg&reflink=desktopwebshare_permalink
   > @natesilver538: It's def easier to say this when we've had a strong year at the website/newsletter but I think people are always going to be interested in reading good, differentiated content from people who work har
   > @rapporteur_news: Europe struggles to scale its start-ups into global tech leaders. Drawing on new BRG research, the authors argue that, as the Commission finalises its merger guidelines. [Partner Content]
   > @gergelyorosz: The same thing is happening with newsletters, as what happened with eg streaming or YouTube channels years ago: everyone and then some started one, because they heard/saw that it's the next big growth
   > @ajavuu: I've been on Substack for ~4 years (44K+ followers) and think it was a big mistake they put all their eggs into trying to be every social media platform (with podcast, long-form video, live video, etc
   > @lionelmedia: The day of the newsletter has not seen its last day. But the reading of such might have indeed. https://www.wsj.com/...
   Also: New York Magazine, TVREV, TechCrunch, Status
