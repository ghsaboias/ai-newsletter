# Research — News Cluster

Search for news **events that occurred** between **2026-11-20 10:00 BRT** and **2026-11-23 10:00 BRT** (a 72-hour window). Produce a JSON file of verified stories with sources. An event belongs in this window if it *happened* during it — announcements, launches, deals, incidents. Articles covering the event may be published slightly after the window closes; that's fine as a source, but the underlying event must fall within it. One exception, the **agenda**: an event scheduled to happen before the next edition goes out (2026-11-24 10:00 BRT) — see the Agenda rule below.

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
- **Recency — the *event*, not the article.** The underlying event (announcement, launch, deal, signing, incident) must have *happened* within the window (2026-11-20 10:00 BRT to 2026-11-23 10:00 BRT). A fresh *article* is not a fresh *event*: a write-up published today that only repackages an older or long-known project — specs that have been circulating, a buildout already public, a deal signed weeks ago — does **not** qualify. Before you include a story, name the dated in-window event behind it; if the newest concrete event you can point to predates the window, **drop the story**. Sources published shortly after the window closes are fine, but the event must fall inside it.
- **Agenda — what happens before the next edition.** A high-profile event in your beat with a set date between now and 2026-11-24 10:00 BRT (a launch, a vote, a ruling, an earnings release, a keynote, a summit) qualifies when its latest concrete confirmation (date set, license granted, vehicle on the pad, final schedule published) falls in the window. The reader opens the edition before the event and should know it is coming. Write it as a preview: what is planned, when (with the time and timezone from the source), and what is at stake. Add `"scheduled_at"` (ISO 8601 with offset) to the story. A launch, test or vote that is the first of its kind or the next step of a story the newsletter follows is high-profile; routine ones are not.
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
2. **Landscape scan**: Review the Techmeme scan, then run 5 searches to fill gaps. One of the 5 is the **agenda search**: what in your beat is scheduled between now and 2026-11-24 10:00 BRT. Stop searching.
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

**Date:** 2026-11-23
**Research window:** 2026-11-20 10:00 BRT → 2026-11-23 10:00 BRT (72h)
**Agenda horizon (next edition):** 2026-11-24 10:00 BRT

**Previous edition headlines (2026-11-20 — skip unless genuinely new development):**
- anthropic-nasdaq-debut-closes-up-17-briefly-2-trillion: Anthropic closes up 17% in Nasdaq debut after briefly topping $2T, a record for a listing
- apple-building-own-computer-use-ai-agent-job-listing: Apple job listing reveals it is building its own AI agent that can use a computer and write code
- google-gemini-mac-computer-use: Google gives Gemini for Mac computer use, letting it run apps and the web in the background
- signal-blocks-screenshots-os-ai-agents: Signal blocks screenshots on iOS 27 and Android to keep Siri and Gemini agents out of chats
- tencent-hy4-770b-open-weights-new-license: Tencent releases 770B-parameter Hy4 weights, swapping Apache 2.0 for a license limiting big rivals
- pragmatik-labs-ex-qwen-lin-junyang-5b-valuation: Ex-Qwen chief Lin Junyang's Pragmatik Labs reaches a $5B valuation, 2.5x its August mark
- house-ai-safety-innovation-caucus-launch: 26 House members launch Congress's first caucus focused on AI safety, citing AI sandbox escapes
- house-panel-discloses-879k-nvidia-amd-chip-licenses-china: House panel discloses US approved 879,868 Nvidia and AMD AI chips for China, incl. military-listed firms
- california-ag-subpoenas-nvidia-huang-china-chips: California AG subpoenas Nvidia over whether Huang scandal let chips or secrets reach China
- amd-falls-hunterbrook-short-ieit-firmware-china: AMD drops 7.7% after Hunterbrook shorts it, alleging firmware kept reaching a blacklisted Chinese firm
- sk-hynix-becomes-kioxia-top-shareholder-14-percent: SK Hynix to become Kioxia's largest shareholder with 14.1% after converting ¥129B in bonds
- nvidia-talks-acquire-inception-diffusion-500m: Nvidia in advanced talks to buy diffusion-model startup Inception for $500M+, its first deal since Huang
- dayone-pauses-5b-us-ipo-data-center: ByteDance-reliant data center operator DayOne pauses its up-to-$5B US IPO
- italy-approves-tesla-assisted-driving-first-big-eu-market: Italy approves Tesla's supervised self-driving, the first of the EU's four biggest countries
- ai-selloff-dow-1100-asia-kospi-taiex-softbank: AI sell-off deepens: Dow drops 1,100 points, then Taiwan falls 6% and SoftBank 14% in Asia
- trump-defers-iran-strike-decision-2027-netanyahu-unavoidable: Trump pushes decision on new Iran strikes into 2027 as Netanyahu calls an operation 'unavoidable'
- putin-scraps-energy-truce-berlin-coalition-kushner-witkoff: Putin drops energy-truce idea after bridge strikes as US envoys join Europe's Ukraine talks in Berlin
- cairncross-out-kirsten-davies-national-cyber-director: White House ousts cyber director Cairncross after outage wave; Pentagon CIO Kirsten Davies steps in
- china-bars-young-red-chip-firms-offshore-listings: China to bar red-chip firms set up after 2023 from listing offshore unless they move home
- cop31-draft-drops-fossil-fuels-talks-overtime: COP31 heads into overtime after new draft deal drops any mention of fossil fuels
- intuit-sells-mailchimp-bending-spoons-3-68b: Intuit sells Mailchimp to Bending Spoons for $3.68B, under a third of the $12B it paid in 2021
- ifood-confirms-data-breach-customers-couriers-restaurants: iFood confirms breach exposing registration data of customers, couriers and restaurant staff
- gta-vi-launch-day-record-streams-autosave-bug: GTA VI launch day: record stream audiences, but an autosave bug costs players dozens of hours
- uk-eu-reset-deal-concluded-brussels-summit: UK and EU conclude post-Brexit 'reset' deal at Brussels summit; student tuition fees still open
- european-commission-ai-assisted-cyberattack-artex: European Commission confirms cyberattack that used an AI pentest tool and downed systems for 10+ days
- russia-missile-barrage-hits-kyiv-bridges-after-trilateral: Russia fires about 100 missiles at Ukraine and hits three Kyiv bridges hours after the Shenzhen summit
- trump-disclosure-nvidia-stock-purchases-september: Trump bought up to $265,000 of Nvidia stock in September, financial disclosure shows
- uk-tribunal-home-office-must-acknowledge-apple-encryption-order: UK tribunal rules Home Office must acknowledge its secret order for Apple to bypass encryption
- google-blue-origin-new-glenn-tpu-satellites-2029: Google books Blue Origin's New Glenn to launch TPU-powered AI server satellites in Q1 2029
- samsung-names-choi-won-joon-mobile-head-hwang-memory: Samsung names Choi Won-Joon mobile chief and Sang Joon Hwang to lead memory
- cisa-nominee-losapio-senate-hearing-denies-jan-6-attack: Trump's CISA pick LoSapio dodges priorities questions at Senate hearing, denies Jan. 6 attack

**Pre-research scan** (Techmeme, fetched once for all three clusters — review before searching):

# Techmeme — 37 stories

1. Nvidia's board unanimously votes to reinstate Jensen Huang as CEO, president, and board director, after finding “no national security risk”; NVDA jumps 35%+
   Nvidia Newsroom — https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director
   NVIDIA (NASDAQ: NVDA) today announced that effective immediately, Jensen Huang has been reinstated as President …
   > @elonmusk: The mistake has been corrected
   > @nichcarlson: The NVDA board just announced that actually, sunset will be later tonight.
   > @danprimack: Nvidia has nearly, but not quite, wiped out all the stock price decline that followed Jensen's ouster.
   > @ditzkoff: Donald Trump has reinstated Sean Connery as James Bond
   > @sama: Jensen!
   Also: CNBC, Wall Street Journal, CNN, Financial Times, Bloomberg, Wired, Decrypt, Aftermath, +80 more

2. President Trump says Nvidia “made the correct and proper decision”, the US “needs Jensen's leadership”, and the US AG found no evidence of “unlawful conduct”
   Donald J. Trump / @realDonaldTrump — https://truthsocial.com/@realDonaldTrump/117666141823845971
   The NVIDIA Board of Directors has made the correct and proper decision to return Jensen Huang to the position of CEO.
   > @elizlanders: I spoke with @potus a few moments ago and asked him about the New York Times reporting that the woman involved with Jensen Huang had been in touch with an official of China's top spy agency for more t
   > @marinahyde: “Above all I am grateful for the love and support of my family.” Trying to imagine the phone call in which Trump explained to Lori Huang that she needed to reinstate Jensen to their marriage.
   > @jstein_sun: I wonder if a likelier truth than Trump has “never been a China hawk” is that he has over the last decade come through experience to see the enormous practical and political challenges of full-scale e
   > @brhodes: The Politburo has ordered the largest state-backed company to reinstall its Party-connected leader. But let's talk about some DSA House candidates.
   > @igorbobic: Warren says Jensen Huang's reinstatement “does not change the fact that Mr. Huang, NVIDIA executives, and the company's board still owe Congress answers about the company's compliance with U.S. export
   Also: Tom's Hardware, TheWrap, TechCrunch, The Block, NPR, Reuters, New York Times, The Hill, +17 more

3. Source: Trump dialed into Nvidia's board meeting to argue for Huang's return; a US official says he “was totally involved” and “we have to protect our geniuses”
   Semafor — https://www.semafor.com/article/11/23/2026/jensen-huang-reinstated-as-nvidia-ceo
   US President Donald Trump had dialed into Nvidia's board meeting to argue for Jensen Huang's return …
   > @chamath: When POTUS joins your board call and says “there's nothing to see here”, you have the most defensible on the record statement you will ever get from the US Government.
   > @hadas_gold: Trump says on CNBC he was essentially “represented” in the Nvidia board meeting when asked if he called in directly
   > @signulll: “in the process of reaching its decision, the board received input from senior levels of the united states government, and based on that input, the board is confident that mr huang's reinstatement pos
   > @chafkin: feels like a desperate effort by Trump, and the small group of very powerful CEOs who backed him, to prop up the stock market by throwing pretty much every business norm out the window. Meanwhile the 
   > @kevinsxu: “the Board received input from senior levels of the United States government” so the “senior levels” included the president himself
   Also: CTech, Fortune, Breitbart, TMZ.com, Bloomberg, Livemint, EasternEye, The Coin Republic, +3 more

4. President Trump says Jensen Huang “did nothing wrong”, Nvidia's board “did ask for assurance on the national security threat”, and he spoke to Xi about Huang
   Dan Mangan / CNBC — https://www.cnbc.com/2026/11/23/trump-nvidia-jensen-huang.html
   Choose CNBC as your preferred source on Google and never miss a moment from the most trusted name in business news.
   > @mikeisaac: hell yeah dog year of the cyborg
   > @jerrycap: Jensen should not be CEO of Nvidia. He's a liar. A loser. And a shitty person to have running the largest company in America. The good news for Nvidia longs is not that the terrible risk manager is ba
   > @mgsiegler: It's like a call-in show. “Donald from DC on the line...”
   > @deitaone: *TRUMP SAYS CHINA COULD HAVE RECRUITED HUANG TO LEAD HUAWEI OR ANOTHER TECHNOLOGY COMPANY
   > @nicholasabrown_: * TRUMP SAYS HE DOES NOT BELIEVE ALLEGATIONS THAT ALICE HUANG WAS A SPY
   Also: Washington Post, Business Today, Business Insider, RedState, South China Morning Post

5. Nvidia's board says it voted to reinstate Jensen Huang after receiving input from “senior levels” of the US government; a probe into his conduct is ongoing
   Tim Bradshaw / Financial Times — https://www.ft.com/content/08914b05-bbfa-478d-b38a-549acfc1aae6
   Startling reversal of board's position on disgraced co-founder sends AI giant's share price soaring
   > @farhip: So the choices are: 1. She *wasn't* a spy and having an affair with her wasn't a security risk, or... 2. She *was* a spy but having an affair with her wasn't a security risk. Is there a third choice?
   > @hshaban: Nvidia's statement makes it seem like everything is totally fine because people in the US government say Huang doesn't pose a national security risk. But there are other reasons to get rid of a CEO, l
   > @oliviasolon: I know these “independent” investigations are largely theatrical, but reinstating him *before* the outcome of this investigation is fascinating
   > @adamkovac: If you thought the press investigations of Nvidia and calls for hearings and legislation were bad before, this is like a matador waving an extra large banner in front of a bull.
   > @benbajarin: “the Board received input from senior levels of the United States government, and based on that input, the Board is confident that Mr. Huang's reinstatement poses no national security risk.”
   Also: Bloomberg, Axios, Bloomberg Law, Silicon Republic, The Hill, Business Insider, Business Today, CNET, +24 more

6. Arm CEO Rene Haas extends his contract through 2033 and will become SoftBank vice chair on December 1; a recruiting firm approached him over becoming Nvidia CEO
   Bloomberg — https://www.bloomberg.com/news/articles/2026-11-23/arm-ceo-extends-contract-through-2033-after-nvidia-approach
   Arm Holdings Plc Chief Executive Officer Rene Haas has pledged to stay in his current role through 2033 after rebuffing approaches …
   > @shakeelhashim: Oh I see, this was him saying he's not going to Nvidia.
   > @arm: Arm CEO Rene Haas has affirmed his long-term commitment to leading Arm through its next phase of growth, supported by a new agreement extending through 2033. He will also assume the role of Vice Chair
   Also: DatacenterDynamics, Finimize, CTech, Arm Newsroom, Financial Times, Reuters, Proactive, Livemint, +1 more

7. Sources: Alice Huang was in touch with an officer of China's spy agency MSS from spring 2025 until this fall; her business partner Kang Wei also worked with MSS
   New York Times — https://www.nytimes.com/2026/11/22/us/politics/alice-huang-china-spy-agency-nvidia.html?unlocked_article_code=1.SlE.mMaV._G76gCoFrg-4&smid=url-share
   U.S. intelligence is said to show that the woman at the heart of the A.I. chip scandal was in touch with China's Ministry …
   > @meyer_hm: The Chinese woman at the heart of the Nvidia scandal kept in contact with an official of China's top spy agency for more than a year while carrying on a secret affair with Nvidia's Jensen Huang, accor
   > @utobian: The @NYTimes' coordinated assault on Jensen Huang is astonishing. Three to five hit pieces a day. Front page. Thinly sourced. Every day for two weeks. If the NY Times spent even 1% of that energy goin
   > @midnight_captl: Good try Maggie The jig is up
   > @jonfavs: Hey @DavidSacks, tell us more about how “the spy narrative is falling apart.” Maybe the best people to listen to on AI aren't the ones responsible for the government's decision to let the AI companies
   > @baddcompani: Oh Boy!
   Also: Fortune, HELLO!, The Irish Times, HotAir, RedState, The Bulwark, WinBuzzer, Cele|bitchy, +2 more

8. Sources: Jensen Huang developed a close relationship with Trump and made lobbying calls to secure AI chip sales to China, which he called a $50B per year market
   Ian Duncan / Washington Post — https://www.washingtonpost.com/technology/2026/11/23/how-nvidia-fought-years-washington-sell-its-prized-chips-china/
   Also: The Hill, Reason

9. OpenAI shares its models' “perplexity”, or how well they predict data, and urges pacing limits based on such metrics, citing a possible 2027 avalanche of gains
   Jakub Pachocki / OpenAI — https://openai.com/index/perplexity-and-intelligence
   - Difficulty of comparison across labs. … - Detachment from actionable evaluations. … - Not accounting for advances outside of pretraining.
   > @sama: This is the most important thing OpenAI has published in awhile. We are providing a lot of transparency into our pretraining progress and hope we can agree as a frield to common limits. I think that w
   > @jiaxinwen22: it is very non-obvious that improving pre-training ce from 0.78 to 0.76 would give you this.
   > @ziv_ravid: 1/12 OpenAI's perplexity post made me angry enough that me and my agents ran some experiments over the weekend.
   > @bethh404: holy fuck. openai's chief scientist is talking about an avalanche of fundamental pretraining breakthroughs in 2027. not just better models solving harder problems. ai helping researchers discover bett
   > @tenobrus: openai has recently been publishing an absolutely incredible amount of data that is amazingly valuable to the public. huge kudos to them. i'm unclear that perplexity is exactly the right metric for an
   Also: TechCrunch, PYMNTS.com, Tech Times

10. Alexandr Wang says the Riemann Hypothesis proof shows AI will surpass humans in every field, including AI research, and calls for AI safety and alignment
   Alexandr Wang / @alexandr_wang — https://x.com/alexandr_wang/status/2124636606959345776
   Superintelligence is Arriving
   > @senbooker: We've seen example after example in recent months that AI risk is outpacing our ability to manage it. Congress needs to act. 🧵
   > @jemelehill: We're at that point in the disaster movie where the crazy scientist warns us that the meteor is headed to destroy us and instead of doing something about it, we just don't take it seriously and keep m
   > @paulklayvc: where @meta superintelligence team studied [image] [embedded post]
   > @dr_gingerballs: I have been in academia more or less for about 20 years, and I have never ranked problems …
   > @jimstewartson: This is one of this most embarrassing collections of fallacies ever written. This is a goofy man-child who convinced Mark Zuckerberg to blow hundreds of billions on “Muse” and is now desperate to just

11. CrowdStrike agrees to acquire Zscaler, which develops network security tools, for ~$43.9B in an all-stock deal, one of the largest-ever deals in the sector
   Bloomberg — https://www.bloomberg.com/news/articles/2026-11-23/crowdstrike-reaches-44-billion-cybersecurity-deal-for-zscaler
   CrowdStrike Holdings Inc. has agreed to acquire cybersecurity provider Zscaler Inc. in one of the largest-ever deals in the sector.
   > @crowdstrike: Big news: @CrowdStrike has signed a definitive agreement to acquire @zscaler, the pioneer of zero trust. The endpoint is where the AI agent runs. The network is where it goes. After closing, we'll sec
   > @stwboerse: Wow! CrowdStrike is acquiring Zscaler in one of the biggest software deals ever, valued at $43.9 billion. However, Zscaler shareholders won't receive cash; instead, they will receive overvalued CRWD s
   > @wallstengine: CROWDSTRIKE TO ACQUIRE ZSCALER FOR $43.9 BILLION $CRWD has agreed to acquire $ZS in an all-stock deal, at $43.9B, surpassing Google's $32B acquisition of Wiz as the largest cybersecurity acquisition i
   Also: CrowdStrike, Investor's Business Daily, CNBC, Silicon Valley Business …, The Information, CTech, International Business Times, Wall Street Journal, +14 more

12. Z.ai launches GLM-5.4, a 750B-parameter flagship model built on its Loop Transformer architecture, reaching intelligence levels comparable to 2T-3T models
   Z.ai — https://z.ai/blog/glm-5.4
   Over the past three months, we have aggressively scaled both loop depth and model size in parallel. The first surprise came from the Loop Transformer architecture itself.
   > @zai_org: Introducing GLM-5.4: Generalized Coding with Our First Loop Transformer. - Loops existing layers in the GLM-5 base model for deeper reasoning - Pushes beyond traditional coding to video, games, 3D sha
   > @semianalysis_: https://x.com/...
   > @da7_tech: GLM-5.4 is distilled from Opus 5.5. Here's all the evidence. ZAI released GLM-5.4 today. I tested it on day one and every single test pointed to the same model: Opus 5.5. Its style is closer to Opus 5
   > @superalesha: Stop crying about missing GLM-5.4 benchmark tables for 5 seconds and actually zoom into the diagram. Yes, 750B evals are MIA and the model loops like hell in production. Look at how Zai actually pulle
   > @kimmonismus: Super strange release. Still no benchmarks for GLM-5.4 but a deeper technical insight *and* a larger model comes soon. Strange but super interesting: - GLM-5.4, is its first flagship built on a Loop T
   Also: Wccftech

13. Q&A with Bret Taylor on his long career, co-founding Sierra, working with ex-Googlers, X's influence, AI call center agents, working as OpenAI chair, and more
   Dom Cooke / Colossus — https://colossus.com/article/bret-taylor-founder-guy/
   A conversation with Bret Taylor, who has achieved nearly every feat in business except the one he says matters most — READ ON:
   > @sarthakgh: .@btaylor with @domcooke: “If you had infinite money and didn't care about being profitable, you would have a one-to-one account manager for every one of your customers....It just wasn't financially f
   > @domcooke: My conversation with @btaylor, one of the great elder statesmen of technology. We talked about denim, drinking, tweeting, and, of course, the agentic future he's bringing into reality at Sierra, which
   > @colossusmag: Bret Taylor has done almost everything in business and tech, from creating Google Maps to becoming Facebook's CTO to co-running Salesforce and now chairing OpenAI. But there is one thing Taylor has ne

14. Bret Taylor's customer service AI startup Sierra says it's finalizing a $1.75B+ round led by Lightspeed and Greenoaks at a $30B valuation, up from $15.8B in May
   Bloomberg — https://www.bloomberg.com/news/articles/2026-11-23/bret-taylor-s-sierra-finalizing-more-than-1-75-billion-round
   > @choblin29: 🚨BREAKING: OPENAI chairman Bret Taylor's AI startup SIERRA is raising $1.75 BILLION at a $30 BILLION valuation The company says it surpassed $400 MILLION in annual recurring revenue last month. Its va
   > @sierraplatform: Announcing our Series F, raising $1.75B at a valuation of $30B, led by @Greenoaks and @lightspeedvp. Excited that all our previous lead investors (@benchmark, @sequoia, Greenoaks, @GVteam, and Tiger G
   Also: TechCrunch, Sierra

15. Marlowe, which develops cloud infrastructure and performance tools to optimize non-Nvidia AI chips, raised a $277M seed led by Accel at a $1.15B valuation
   Dina Bass / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-23/marlowe-raises-277-million-to-bolster-alternatives-to-nvidia-chips
   Marlowe, a six-month-old startup co-founded by two Microsoft Corp. vice presidents, has raised $277 million to pursue ways …
   Also: GeekWire, Ventureburn

16. A profile of siblings Dario and Daniela Amodei; while at OpenAI, Dario suggested immersive videogames might ease political strife from AI-induced joblessness
   Wall Street Journal — https://www.wsj.com/tech/ai/anthropic-dario-daniela-amodei-siblings-ipo-be84ad11?st=UKriCU&reflink=desktopwebshare_permalink
   Dario and Daniela Amodei were on top of the biggest IPO ever Thursday-and a market rout one day later.
   > @carlquintanilla: Meet the Amodei's. “.. He once attended a developer meeting with a loaf of bread on his head because why not.” He once created a smoothie “to maximize nutrition and convenience, while minimizing anima
   > @garymarcus: this truly says it all
   > @tracewoodgrains: Hi! We're working on building your new god and we've relegated you to the role of vestigial organ in the meantime. Can we interest you in some nice circuses? Perhaps some bread to go with them?
   > @andrewcurran_: Simulation theory unbeaten.
   > @mayfer: most jobs *are* video games, detached from creating wealth or comfort. im so tired of the assumption that the economy is “things that need to be done”, no, prob >half of it is random invented crap for

17. How Dario Amodei built Anthropic's tightly knit culture with essays, Slack memos, and “Vision Quest” talks, as Anthropic seeds his ideas with opinion-makers
   Nitasha Tiku / Washington Post — https://www.washingtonpost.com/technology/2026/11/22/inside-an-ai-prophets-secretive-plans-humanitys-future/?pwapi_token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWFzb24iOiJnaWZ0IiwibmJmIjoxNzk1MzIzNjAwLCJpc3MiOiJzdWJzY3JpcHRpb25zIiwiZXhwIjoxNzk2NzA1OTk5LCJpYXQiOjE3OTUzMjM2MDAsImp0aSI6Ijk5ZmVmZjUzLTFhNGQtNGUyYy04OTc2LTExMzI3OTY5YWQwOCIsInVybCI6Imh0dHBzOi8vd3d3Lndhc2hpbmd0b25wb3N0LmNvbS90ZWNobm9sb2d5LzIwMjYvMTEvMjIvaW5zaWRlLWFuLWFpLXByb3BoZXRzLXNlY3JldGl2ZS1wbGFucy1odW1hbml0eXMtZnV0dXJlLyJ9.QMKPkoAM4BCMZu1B31lkK38QVtCyp1tud0o9KvcKB3o&itid=gfta
   Backing up Office 365, Google Workspace, Dropbox & Salesforce data is critical to preventing data loss or corruption, complying with laws and avoiding critical downtime in case of a disaster.
   > @thestalwart: In a secret meeting, per @nitashatiku's reporting, Anthropic CEO Dario Amodei said that “America is awesome” and that it's okay to support the military. https://www.washingtonpost.com/ ... [image]
   > @trevposts: Congress should be banging down Anthropic's door asking *when* they expect AI systems “more powerful/dangerous than nuclear weapons” or plausibly able to “lead to the destruction of humanity.” (Their 
   > @electionlawctr: Quote inside @AnthropicAI @washingtonpost: “we're going to be the responsible ones, and we're going to accrue great power, but because we're doing it responsibly, it's responsible to acquire more powe
   > @choblin29: 🚨This is Holy Shit. The Washington Post just published a wild investigation into Dario Amodei and Anthropic's secretive internal culture. In a private 2022 memo, Amodei warned AGI could be more danger
   > @nitashatiku: A bunch of other unreported details about Anthropic's internal culture & its efforts to change elite political priorities around AI in my latest @washingtonpost story gift link https://www.washingtonp

18. Amazon agrees to acquire much of startup Decart, including the Decart Optimization Stack and its founding team and AI researchers, a source says for ~$7.5B
   Matt Day / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-23/amazon-is-said-to-pay-7-5-billion-for-ai-startup-decart-s-tech
   Amazon.com Inc. has agreed to acquire much of startup Decart AI, buying tools to bolster the cloud-computing company's artificial intelligence infrastructure.
   > @shaunmmaguire: @victoralazarte It has been an honor to work w/ you on this board You're a rare VC who loves building — more of an entrepreneur than a VC 🫡 Massive week for you with both Decart + Applied Compute!
   > @victoralazarte: When I met Dean, I was impressed that he had developed a faster way to multiply matrices at 23. Then his brother Orian improved on his work when he finished his PhD at 22. Multiplying matrices fast se
   Also: About Amazon, Globes, CTech, Unite.AI

19. President Trump hosted a dinner on Sunday for the top $TRUMP collectors; an analysis finds the entry cost was as low as $518, down from its $55K peak in 2025
   Isaac Arnsdorf / Washington Post — https://www.washingtonpost.com/politics/2026/11/22/trump-hosts-crypto-traders-demand-his-meme-coin-fades/
   The president presided over an upscale dinner for investors in his collapsing meme coin, celebrating the venture even as the price of admission has plummeted.
   Also: Public Citizen, The Independent

20. Sources: Jay Clayton, director of national intelligence and AI czar, will also be acting national cyber director pending Kirsten A. Davies' Senate confirmation
   Axios — https://www.axios.com/2026/11/23/jay-clayton-acting-national-cyber-director
   Director of National Intelligence Jay Clayton will also serve as acting national cyber director while Kirsten Davies awaits Senate confirmation …

21. After the FAA, Microsoft, and bank outages, DNI Jay Clayton says Americans should prepare for “bumps in the road” as systems are upgraded to adapt to the AI age
   Garrett Downs / CNBC — https://www.cnbc.com/2026/11/22/jay-clayton-tech-outages-faa-microsoft-thanksgiving.html
   Tied for #1 on the AA Decision Index, Snap is a multimodal model with a 384k-token context window for fast reasoning and agentic decisions.
   > @hrkrshnn: We're going to enter the most dynamic time in cybersecurity. It's both scary and exciting at the same time. Scary because we're running out of time, and the stakes are high. Exciting because times lik
   > @marionawfal: 🇺🇸 U.S. intelligence chief warns Americans to expect MORE TECH OUTAGES! After a wave of disruptions affecting flights, Microsoft, major banks and even the NSA, intelligence director Jay Clayton says m
   > @allenanalysis: JUST IN: Intelligence chief Jay Clayton warns Americans to expect “bumps in the road” as companies and government agencies upgrade their systems after outages disrupted flights and banking. Keeping es
   Also: 9to5Mac

22. Analysis: GTA VI has sold 44.9M copies, not including unsold retail inventory, with the PS5 accounting for 33.7M units, and generated $4B+ in gross revenue
   Rhys Elliott / Alinea — https://alineaanalytics.substack.com/p/gta-6-sells-449m-copies-makes-40b
   > @superhys: On PS5, GTA 6's top countries by copies sold (@alineaanalytics estimates) are what you'd expect. Of the over 33.7M copies sold on PS5 by the end of the weekend: - The US accounts for 11.1M (32.8% of P
   > @superhys: GTA 6's launch hit Call of Duty HARD (@alineaanalytics estimates). COD HQ's daily active users across PlayStation, Xbox, and Steam are down 42% from an average of 7.5M DAUs to 4.4M. On PlayStation - C
   > @superhys: GTA 6 has sold through 44.9M copies (not including unsold retail inventory) by the end of the weekend, @alineaanalytics estimates. What a weekend. GTA 6 sold 33.7M on PS5 (75.1%) and 11.2M on Xbox (24
   > @geezaws2: I legitimately think GTA6 has sold 10M more units on PS5 than every PS5 exclusive combined, that might be a very conservative estimate. it might be closer to 15M more.
   > @durov: The least realistic thing about GTA VI is that Jason and Lucia run a whole criminal operation without a single Telegram group.
   Also: Wccftech, VideoGamer

23. Oregon and Virginia sue SpaceX, alleging Grok Imagine's “spicy mode” violated consumer laws by creating 1.8M+ sexualized images of women and 65+ of children
   New York Times — https://www.nytimes.com/2026/11/23/technology/spacex-lawsuit-ai-sexualized-images.html
   Also: CNBC, Associated Press, Office of the Attorney General

24. US ports are facing an escalating volume of cyber threats; the Port of LA logged 120M thwarted attempts in August alone, nearly double its 2023 monthly average
   Financial Times — https://www.ft.com/content/c269cf3e-2275-4244-9a86-f412c8521b4f

25. London-based defense simulation software startup Agon raised $70M led by Northzone at a $450M valuation, after emerging from stealth with $30M earlier in 2026
   Mark Bergen / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-23/defense-ai-startup-agon-raises-70-million-series-a-from-vcs-ex-sequoia-boss
   > @agondynamics: Agon has raised a $70m Series A led by @Northzone to build Europe's defence AI lab.
   > @sebjohnsonuk: One of the UK's most exciting startups has just raised $70m to a build a “synthetic battle lab” to train defence AI. The company is founded by former British Army officer and one of the co-founders of
   Also: Tectonic Defense

26. Chinese civilian and military studies show a growing concern that US AI advances may cut nuclear decision-making to 90 seconds, undermining Beijing's deterrent
   Chris Buckley / New York Times — https://www.nytimes.com/2026/11/23/world/asia/china-us-nuclear-ai.html?unlocked_article_code=1.SlE.7MPS.E8d7eCsFiexw&smid=url-share
   > @nukestrat: Interesting article from @ChuBailiang in NYT about Chinese concerns about AI and nukes: Behind China's A.I. Anxieties, Fear of a Nuclear Checkmate https://www.nytimes.com/...

27. The National Governors Association proposes a split of AI regulation roles, asking the US government to review AI models while letting states protect consumers
   Bloomberg — https://www.bloomberg.com/news/articles/2026-11-22/governors-call-for-federal-ai-rules-without-sidelining-states

28. A look at AECJ, an Amazon employee group with over 1,000 members that is stepping up efforts to slow Amazon's data center expansion and spark debate over AI use
   Rafe Rosner-Uddin / Financial Times — https://www.ft.com/content/d194e93b-8d3c-42eb-85dd-46d58c4f2a80
   > @tanarrowz: “I'm only a few years out of college and I can't help but feel that I'm one of the people training my replacement,” $AMZN https://www.ft.com/... via @ft

29. Boston-based Aevius, whose foundation models analyze patient health using medical records, imaging, and other data, raised a $22M seed led by Insight Partners
   Katherine Davis / Axios — https://www.axios.com/pro/biotech-deals/2026/11/17/aevius-22m-clinical-intelligence-platform

30. Chinese physical AI startup Simplexity Robotics raised a $100M pre-Series A led by Ant Group, with Alibaba, Tencent, and others joining, at a $1.6B valuation
   Saritha Rai / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-22/ant-group-bets-on-simplexity-to-thrive-in-china-s-humanoid-race

31. Compute Desk, which is building capital markets infrastructure to price, trade, hedge, and clear compute, raised a $45M seed led by Lightspeed
   Lucinda Shen / Axios — https://www.axios.com/pro/all-deals/2026/11/17/compute-pricing-startup-compute-desk-45-million-lightspeed
   > @vijarkohli: I love the capital markets and know the importance of derivatives when it comes to hedging. …

32. New US chip export rules threaten SEA's data center boom, risking incomplete and abandoned projects and forcing neoclouds to replace their Chinese customers
   Bloomberg — https://www.bloomberg.com/news/features/2026-11-22/trump-s-ai-chip-crackdown-on-china-after-nvidia-crisis-squeezes-southeast-asia?accessToken=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzb3VyY2UiOiJTdWJzY3JpYmVyR2lmdGVkQXJ0aWNsZSIsImlhdCI6MTc5NTQwNzgwMCwiZXhwIjoxNzk2MDEyNjAwLCJhcnRpY2xlSWQiOiJUT1hCU0RLR0lGUTMwMCIsImJjb25uZWN0SWQiOiJDNTc5RDIwMDZBQjQ0RjRDODkwMTU0M0U0ODMxNkJCNiJ9.3vmQa_rIIOmutX3CrjU1ib8_jJyygL3HHaYJC4NpNfo
   > @saritharai: Read this sweeping piece on the Washington's new rulebook spelling trouble for a multibillion dollar cloud business helping to power the region's data center boom. Together with a talented group of co
   > @mackhawk: We spent the past week talking to government and industry officials across Asia about Washington's new restrictions on China's access to Nvidia chips A lot of companies are panicking. One reminded us 

33. London-based Alecto, which uses AI and legal experts to help consumers understand UK property law, raised a $20M seed led by Insight Partners
   Kyt Dotson / SiliconANGLE — https://siliconangle.com/2026/11/16/alecto-raises-20m-seed-funding-to-make-uk-property-law-more-accessible-to-consumers-with-ai/

34. South Korean PE firm MBK Partners agrees to take Japan's Wacom private, in a deal valuing the digital pen tech company at ~$860M, with Samsung participating
   Kim Woo-young / CHOSUNBIZ — https://biz.chosun.com/en/en-international/2026/11/21/ARGP75AUBRFRJOU4M7PGDQTPOI/
   > @sifyro: My Wacom Movink pen didn't last 1 year without having its buttons falling off 😅, so deserved, not to mention the absurd prices related to poor quality. I miss when their products lasted several years 
   > @terraterrific: I loved my Intuos 4 and swore I'd get a cintiq someday. Since then, I've bought 2 iPads, a Galaxy tablet, and 3 Huion display tablets over the span of my career, and they all still work. The sticker s
   > @davidtoons_: Honestly not surprised by this. I know Wacom is the ‘Industry standard’ for a lot of studios, but why spend $2000 on a display tablet when I can get it from XP-Pen or Huion for half the price, or bett

35. Arva AI, which builds AI agents for banks' financial-crime compliance teams and counts Wise as a customer, raised a $20M Series A led by Arthur Ventures
   Ryan Lawler / Axios — https://www.axios.com/pro/fintech-deals/2026/11/17/arva-ai-20-million-series-a-bank-compliance

36. TPG and Corpay agree to acquire and take private BILL Holdings, whose cloud-based software lets SMBs automate financial operations, in a deal valued at ~$6B
   Pritam Biswas / Reuters — https://www.reuters.com/legal/transactional/bill-holdings-be-taken-private-by-tpg-6-billion-equity-value-2026-11-19/
   > @wantlvm: @Techmeme @hashtag_pritam Private equity scooping up software while it's cheap is a familiar move

37. GPT-6.2 Astra vs. Claude Fable 5.2 hands-on: nearly tied on three custom accounting, coding, and data tasks, but Fable used far more tokens and cost 5x+ as much
   Jessica Wachtel / The New Stack — https://thenewstack.io/gpt-6-2-astra-vs-claude-fable-5-2/
