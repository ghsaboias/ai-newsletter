# Research — News Cluster

Search for news **events that occurred** between **2026-11-23 10:00 BRT** and **2026-11-24 10:00 BRT** (a 24-hour window). Produce a JSON file of verified stories with sources. An event belongs in this window if it *happened* during it — announcements, launches, deals, incidents. Articles covering the event may be published slightly after the window closes; that's fine as a source, but the underlying event must fall within it. One exception, the **agenda**: an event scheduled to happen before the next edition goes out (2026-11-25 10:00 BRT) — see the Agenda rule below.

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
- **Recency — the *event*, not the article.** The underlying event (announcement, launch, deal, signing, incident) must have *happened* within the window (2026-11-23 10:00 BRT to 2026-11-24 10:00 BRT). A fresh *article* is not a fresh *event*: a write-up published today that only repackages an older or long-known project — specs that have been circulating, a buildout already public, a deal signed weeks ago — does **not** qualify. Before you include a story, name the dated in-window event behind it; if the newest concrete event you can point to predates the window, **drop the story**. Sources published shortly after the window closes are fine, but the event must fall inside it.
- **Agenda — what happens before the next edition.** A high-profile event in your beat with a set date between now and 2026-11-25 10:00 BRT (a launch, a vote, a ruling, an earnings release, a keynote, a summit) qualifies when its latest concrete confirmation (date set, license granted, vehicle on the pad, final schedule published) falls in the window. The reader opens the edition before the event and should know it is coming. Write it as a preview: what is planned, when (with the time and timezone from the source), and what is at stake. Add `"scheduled_at"` (ISO 8601 with offset) to the story. A launch, test or vote that is the first of its kind or the next step of a story the newsletter follows is high-profile; routine ones are not.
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
2. **Landscape scan**: Review the Techmeme scan, then run 5 searches to fill gaps. One of the 5 is the **agenda search**: what in your beat is scheduled between now and 2026-11-25 10:00 BRT. Stop searching.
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

**Date:** 2026-11-24
**Research window:** 2026-11-23 10:00 BRT → 2026-11-24 10:00 BRT (24h)
**Agenda horizon (next edition):** 2026-11-25 10:00 BRT

**Previous edition headlines (2026-11-23 — skip unless genuinely new development):**
- anthropic-alpoge-claude-riemann-hypothesis-proof-verified: Anthropic mathematician and Claude prove the Riemann hypothesis; Lean community certifies the proof
- openai-pachocki-perplexity-industry-limits: OpenAI discloses its models' perplexity for the first time and proposes industry-wide development limits
- amazon-buys-decart-optimization-stack-7-5b: Amazon buys Decart's AI optimization tech and team in a ~$7.5B deal to boost Trainium
- sierra-series-f-1-75b-30b-valuation: Bret Taylor's Sierra raises $1.75B at a $30B valuation, double its May mark
- oregon-virginia-first-states-sue-spacex-grok-images: Oregon and Virginia become the first states to sue SpaceX over Grok's sexualized images
- zai-glm-5-4-750b-loop-transformer: Z.ai launches GLM-5.4, a 750B flagship built on a Loop Transformer, without benchmark scores
- gta-vi-3-79b-day-one-record-45m-copies-weekend: GTA VI posts a record $3.79B on day one; estimates put launch-weekend sales near 45M copies
- nvidia-reinstates-jensen-huang-ceo-trump-involvement: Nvidia board reinstates Jensen Huang as CEO after Trump intervenes; stock jumps about 30%
- arm-ceo-haas-extends-to-2033-softbank-vice-chair: Arm CEO Rene Haas, courted for Nvidia's top job, extends contract to 2033 and joins SoftBank as vice chair
- marlowe-277m-seed-non-nvidia-inference-data-centers: Ex-Microsoft execs' Marlowe raises $277M seed at $1.15B to run data centers on non-Nvidia chips
- simplexity-robotics-100m-ant-group-1-6b: Ant Group leads $100M round in Chinese humanoid startup Simplexity at a $1.6B valuation
- oracle-says-openai-data-center-buildout-fully-funded: Oracle says its OpenAI data-center contract is fully funded, rebutting vendor-financing reports
- cop31-collapses-no-deal-fossil-fuels-antalya: COP31 collapses without a deal after EU and others reject text that omitted fossil fuels
- iran-strikes-bahrain-tankers-hormuz-araghchi-islamabad-mou-dead: Iran strikes Bahrain again and tankers burn near Hormuz as Tehran declares June truce memo dead
- asia-props-up-markets-after-worst-week-since-2020: Taiwan, China and Korea move to prop up stocks after the worst global week since 2020
- crowdstrike-acquires-zscaler-43-9b-all-stock: CrowdStrike agrees to buy Zscaler for $43.9B in stock, the largest cybersecurity deal ever
- zelensky-agrees-trilateral-talks-before-christmas-g20-miami: Zelensky agrees to US-proposed talks with Russia before Christmas, eyes G20 in Miami
- ariane-6-amazon-leo-launch-nov-24-after-vulcan-failure: Ariane 6 retries launch of 36 Amazon Leo satellites Tuesday, Amazon's first since Vulcan failure
- lilly-acquires-loqus23-huntingtons-725m: Lilly buys LoQus23 for up to $725M to get a first-in-class oral Huntington's drug candidate
- trump-blocks-us-data-centers-overseas-tax-threat: Trump says US firms won't be allowed to build data centers abroad, threatens a 'tremendous tax'
- eu-budget-2028-2034-3-percent-big-tech-levy: EU's Costa proposes 2028-2034 budget with a 3% levy on big tech digital revenue
- drones-hit-russian-ships-gulf-of-finland-and-libya: Drones hit Russian ships off Finland and in Libya; Ukraine claims the Benghazi strike
- us-outage-wave-delta-fbi-ncic-breach-clayton-cyber: Delta stalls Atlanta flights and FBI probes NCIC breach as Clayton takes acting cyber role
- un-autonomous-weapons-talks-end-no-binding-rules-2028: UN talks on AI weapons end without binding rules; states pledge draft 'killer robot' rules by 2028
- democrats-clinch-258-house-seats-largest-since-1992: Democrats clinch at least 258 House seats, the largest majority since 1992
- sec-probes-nvidia-accounting-shares-fall-14-percent: SEC is probing Nvidia's accounting; shares fall 14% to $125.53 on Friday
- south-korea-education-minister-resigns-ai-exam-cheating: South Korea's education minister resigns after AI cheating scandal at university exams

**Pre-research scan** (Techmeme, fetched once for all three clusters — review before searching):

# Techmeme — 44 stories

1. Sources: Trump had JD Vance lead the push to reinstate Jensen Huang, including working to assure Nvidia's board that Huang was not facing criminal charges
   New York Times — https://www.nytimes.com/2026/11/23/technology/trump-nvidia-huang.html?unlocked_article_code=1.SlE.plCA.zs7Mh9MXa5RG&smid=url-share
   President Trump decided he wanted to do whatever he could to help Mr. Huang get his old job back, two people familiar with the matter said.
   > @dcpoll: “All those guys knew about it,” Trump said, specifically citing AG Blanche and DNI Clayton. “I had to go to them before I recommended this. Look, I can't do this and then all of a sudden have somebody
   > @semaforben: Does not seem like Trump is going to let Vance distance on this one, the way he did on Iran.
   > @jonathanvswan: “I just thought he should be running the company, and I didn't know it was going to have this kind of an impact,” the president said. “I've never seen anything quite like it actually. The stock is up.
   > @kareemrifai: Incredible: JD Vance spoke privately with Jensen Huang over the weekend and gave the Nvidia board assurances that the administration didn't believe that Huang posed a national security risk. Free ammo
   > @daviddunn177: Led by his VP.
   Also: Spyglass, Wall Street Journal, NBC News, Bloomberg, Politico, NBC News, Semafor, StrictlyVC, +5 more

2. Sources: a Silicon Valley war room, including Travis Kalanick, Gavin Baker, Brad Gerstner, and Marc Andreessen, lobbied Trump and JD Vance to reinstate Huang
   Financial Times — https://www.ft.com/content/82d3be02-8ac7-4acb-aefa-6e3722ee05cc
   Silicon Valley titans enlisted US president and JD Vance to rescue the billionaire tech boss whom they viewed as critical for the AI industry
   Also: Business Insider, Globe and Mail, Popular Information, The Independent, Channel NewsAsia, Yahoo Finance

3. Sources: Trump and JD Vance were convinced Jensen Huang alone protected US-made open-weight AI models; Nvidia bought Hugging Face and invested in Reflection AI
   Reuters — https://www.reuters.com/world/us/trump-saw-nvidias-huang-protector-open-weight-ai-models-sources-say-2026-11-23/
   US President Donald Trump and Vice President JD Vance personally intervened in Nvidia's (NVDA.O) decision to reinstate CEO Jensen Huang …
   > @dseetharaman: Jensen's support for American open-weight AI models helped win him allies in the White House, my colleagues report. https://www.reuters.com/... [image]
   Also: Business Insider

4. Sources: Trump pushed Nvidia to reinstate Jensen Huang after allies argued he was “too big to fail” for the US economy and a victim of “deep state” maneuvering
   Axios — https://www.axios.com/2026/11/23/trump-vance-jensen-huang-nvidia-ceo-return
   > @rick_wiley: It's his intelligence community.
   > @jakewilkns: New from @m_ccuri @MarcACaputo and @axiosalex: “Huang's allies appealed to Trump's longstanding distrust of the intelligence community. A Trump adviser said allies sought to convince Trump that “deep 
   > @danprimack: “Too big to fail”: The economic fear behind Jensen Huang's Nvidia comeback https://www.axios.com/2026/11/23/ trump-vance-jensen-huang-nvidia-ceo- return
   > @marcacaputo: “Jensen is too big to fail” https://www.axios.com/2026/11/23/ trump-vance-jensen-huang-nvidia-ceo- return
   Also: The Information, The Verge, Variety, The Conversation

5. President Trump dismissed US intelligence findings to reinstate Jensen Huang, saying on CNBC he needed to stop market losses; Trump held $12M+ of NVDA in 2025
   Peter Baker / New York Times — https://www.nytimes.com/2026/11/23/us/politics/trump-nvidia-national-security.html?unlocked_article_code=1.S1E.Kgj2.0MiuBqGVK4xy&smid=url-share
   > @newtgingrich: There is something profoundly wrong about Jensen Huang having a relationship with a Chinese Communist Spy and helping China get a huge number of very advanced computer chips when that was specifically
   Also: Euronews, The Daily Beast, Washington Examiner

6. Sources: Trump dialed into Nvidia's Sunday board meeting to argue for Huang's return; the White House communications director says Trump “was totally involved”
   Semafor — https://www.semafor.com/article/11/23/2026/jensen-huang-reinstated-as-nvidia-ceo
   > @weijia: In an ongoing interview, Trump says if Huang had not been reinstated at Nvidia, Xi might have called and asked him to lead a Chinese company. If Huang was “mad” enough at the U.S. Trump said he may ha
   > @kaitlancollins: When Jensen Huang was ousted, stocks fell. When he was reinstated, they soared, boosting not only his own personal fortune but also likely the president's, given he owns millions in Nvidia stocks, whi
   > @mmpadellan: It really should be illegal for the President of the United States to buy millions of dollars in stocks and manipulate the stock market the way trump is doing. And if you think it SHOULDN'T be illegal
   > @rogoswami: MAJOR: President Trump dialed into Nvidia board meeting to argue for Jensen's return, source with knowledge tells me - WH affirms to @semafor “President Trump was totally involved and this is a great 
   > @timsweeneyepic: This is a note of appreciation to Apple and Google that, through 6 years of harsh antitrust litigation and regulatory advocacy, they never once proposed the sort of corrupt, freedom-ending marriage of
   Also: Stratechery, Aftermath, TBPN, CNBC, Light Reading, American Prospect, Bloomberg, Axios, +10 more

7. Trump says “I made the deal” for Jensen Huang's return, Nvidia's board asked for guarantees he wasn't a national security threat, and “we gave them assurances”
   CNBC — https://www.cnbc.com/2026/11/23/trump-nvidia-jensen-huang.html
   > @atrupar: Trump on CNBC claims that the government has conducted a “very thorough investigation” into Jensen Huang and concluded “he's done nothing wrong,” adding that “we have to protect our geniuses”
   > @ronwyden: Jensen Huang's reinstatement shows that under Trump, Vance, and Rubio, our national security is for sale. We will all pay the price for letting China plunder America's cutting edge technology. In Janu
   > @atrupar: Trump says Jensen Huang is “exonerated”
   > @samstein: I think it's worth being candid about what happened here. The US government pressured the board of a private company to reinstate a CEO who had compromised US national security and broken serious inte
   > @rakeshsfnyc: “Government shouldn't pick winners and losers.” “Huang should be CEO.” I (and my portfolio) am glad to have Jensen back. But it's funny how pliable orthodoxy is.
   Also: Decrypt, Tom's Hardware, Agence France-Presse, El País, Axios, Bloomberg, Helsinki Times, Mashable, +20 more

8. Sources: Jensen Huang disclosed additional affairs beyond the two already reported during his Sunday meeting with Nvidia's board, but was remorseful about them
   Wall Street Journal — https://www.wsj.com/business/nvidia-jensen-huang-white-house-9ad03961?st=HzeUyV
   Trump made clear he wanted the Nvidia CEO reinstated; on Monday he touted the decision, saying the market proved it was right
   > @lookner: WSJ: Jensen Huang on Sunday “disclosed to the board additional affairs beyond the two that had been widely reported, but he was contrite about his behavior, people with knowledge of the discussion sai
   > @willoptions: I know it's been a big day but lmao https://www.wsj.com/... [image]
   > @quinnypig: I really want to know how Nvidia's code of conduct doesn't get laughed out of the room by its employees at this point. [embedded post]
   > @ltgetspolitical: Lmao. This guy has been fucking the free world and on a variety of levels at that.
   > @alexbward: “Huang disclosed to the board additional affairs beyond the two that had been widely reported, but he was contrite about his behavior, people with knowledge of the discussion said.” https://www.wsj.co
   Also: New York Times, Fortune, Drezner's World, The Daily Beast, naked capitalism, NBC News, Coinpaper, New York Post, +3 more

9. Sources: Nvidia board's decision to reinstate Jensen Huang was made without consulting Nvidia's senior leadership, who were only informed at the last minute
   Bloomberg — https://www.bloomberg.com/news/articles/2026-11-23/nvidia-s-about-face-on-huang-made-without-consulting-leadership?accessToken=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzb3VyY2UiOiJTdWJzY3JpYmVyR2lmdGVkQXJ0aWNsZSIsImlhdCI6MTc5NTQ1NzIwNCwiZXhwIjoxNzk2MDYyMDA0LCJhcnRpY2xlSWQiOiJUT1lTSEJUOU5KTFgwMCIsImJjb25uZWN0SWQiOiIxOTMwQzdBNkYyODA0MTg4OTZCRjk3QzUyQ0MxMkVDOCJ9.IJrL9yr24JoXxWXYxSUVa_ozWmdZcLe53HNPSYufCkU
   > @cindygallop: JESUS H FUCKING CHRIST. All my sympathies are with Colette Kress. That was the Glass Cliff to end all glass cliffs. ‘The process involved Trump but excluded interim CEO Colette Kress and other top exe
   > @moorehn: Of course they locked the acting CEO (a woman) out of the decision to reinstate Huang at NVIDIA
   > @mishalhusain: Jensen Huang return - organised in the space of a few hours on Sunday. Trump was involved, Nvidia's acting CEO was excluded, @business reports ⬇️ https://www.bloomberg.com/...
   > @maryellenklas: Exclusive: Nvidia's about face on Huang was made without consulting senior leadership. (Gift link) https://www.bloomberg.com/...
   Also: Washington Post, The Independent, Hindustan Times, Associated Press, Coinpedia Fintech News, The Daily Beast, Ars Technica, CNBC, +6 more

10. Jensen Huang returned to Nvidia's Santa Clara headquarters on Monday to cheers from employees and said “I'm gonna be a better CEO the second time around”
   Geoff Weiss / Business Insider — https://www.businessinsider.com/jensen-huang-returns-to-nvidia-hq-im-terribly-sorry-2026-11
   > @aburducky: if you come for the king, you best not miss
   > @gavinsbaker: Scenes from Nvidia headquarters as Jensen comes back. The Nvidia employees wanted him back more than anything. Grateful to the President, everyone in the administration, everyone who signed the petiti
   > @mvcinvesting: Just look at how much it means to NVIDIA employees to see Jensen Huang back. I've never seen anything quite like this.
   > @jerrycap: Everyone knows this is exactly why America sucks. Hence the blue wave and the incoming communism. Well deserved. Idiots the entire lot.
   > @nvidia: NVIDIA (@nvidia) on X
   Also: South China Morning Post, Euronews, Vanguard News, ABC News, TechCrunch, The Verge, The National, صوت …, +2 more

11. Nvidia's board says it is starting a search to fill a new position, Chief Compliance Officer, reporting to the Nominating and Corporate Governance Committee
   Anhata Rooprai / Reuters — https://www.reuters.com/technology/nvidia-reinstates-jensen-huang-ceo-2026-11-23/
   > @rga: When you love your work, it doesn't feel like work at all [embedded post]
   > @caseynewton: Absolute dream job ... I hear it comes with 52 weeks of vacation per year
   > @seyitaylor: and when the compliance officer finds a breach of compliance, what then?
   > @caspiancey: Why? They just proved it's unnecessary.
   Also: investor.nvidia.com, Tech Monitor, Semafor, Los Angeles Times, Korea JoongAng Daily, Bloomberg, CNBC, Punch Newspapers, +2 more

12. Nvidia's board says it voted to reinstate Jensen Huang after receiving input from “senior levels” of the US government; a probe into his conduct is ongoing
   Tim Bradshaw / Financial Times — https://www.ft.com/content/08914b05-bbfa-478d-b38a-549acfc1aae6
   > @paulg: I've never known the tech world to be more unanimous about anything than they are about Jensen Huang. Everyone in tech thinks the board made a huge mistake. Except the board. But they are not in tech.
   > @minhasnajma: NYT scrambling to find more stories on how he was a mean arrogant man...because he tipped too well and left the waiters feeling bad because they felt they got charity! #JensenHuang 🍾🍾🍾🍾 https://www.bl
   > @farhip: So the choices are: 1. She *wasn't* a spy and having an affair with her wasn't a security risk, or... 2. She *was* a spy but having an affair with her wasn't a security risk. Is there a third choice?
   > @hshaban: Nvidia's statement makes it seem like everything is totally fine because people in the US government say Huang doesn't pose a national security risk. But there are other reasons to get rid of a CEO, l
   > @davidpattersonx: Jensen is back. “NVIDIA is commencing a search to fill a new position, Chief Compliance Officer, to oversee compliance across NVIDIA.” I nominate @compliantvc for this new position.
   Also: Bloomberg, National Review, Euronews, Metro.co.uk, Livemint, Information Age, Business Insider

13. Sony says GTA VI is the biggest launch in PlayStation history across five generations, with 39M+ unique PS5 players logging 683M hours from November 19 to 22
   Tim Turi / PlayStation.Blog — https://blog.playstation.com/2026/11/23/thank-you-for-making-grand-theft-auto-vi-the-biggest-launch-in-playstation-history/
   Celebrating the PlayStation community and Rockstar Games for creating an incredible moment in gaming and entertainment.
   > @thegamingledger: This game has already made a massive dent in consumer resistance to digital distribution, conditioning even the average gamer that would traditionally buy the physical version, to accept digital purch
   > @ericdjuly: As I've said. GTA shouldn't even be discussed even as a ‘mainstream’ product. It's not a thing that any other property can do and will never be replicated. It plays by a completely different set of ru
   > @oliver_drk: It's almost as if Sony deliberately issued this press release to counter the latest GTA VI estimates from Alinea Analytics. As of November 22 Alinea had PlayStation at 33.7 million. But now we know fr
   > @weawokenthehive: Staggering. Just staggering numbers. The PlayStation marketing deal looks to have (unsurprisingly) paid off big time for Sony, I know several non-gamer people who have bought PlayStation 5s for this. 
   > @josiahrenaudin: The largest non-launch/holiday moment for newly connected PS5s Just incredible
   Also: GamesIndustry.biz, Engadget, Eurogamer.net, GamesMarket, KitGuru, TheGamer, Comic Book

14. Filing: the US Commerce Department added Megaspeed and six other companies to its Entity List on November 23, barring US chip sales to them without a license
   Ashley Gold / Semafor — https://www.semafor.com/article/11/23/2026/commerce-to-add-megaspeed-to-trade-blacklist
   The Trump administration on Monday added the company at the heart of the Nvidia scandal, Megaspeed, to a trade blacklist designed …
   > @chrisrmcguire: The Commerce Department just placed Megaspeed on the Entity List. But shockingly, the rule omitted the key provision that would have banned Megaspeed from buying AI chips, so it has ZERO effect! Comme
   > @traceyryniec: Gosh. Thanks for doing your job 2 years later.
   > @ryangirdusky: This is the company Jensen Wang's mistress was an executive of and that allegedly he personally advocated for and prevented from getting on the blacklist
   > @houseforeign: Too little too late. Yet another face-saving move by the Trump administration to cover for its prior failure to act.
   > @mmcassella: It's official: Commerce this afternoon added Megaspeed and some affiliates to its trade blacklist, taking a step a number of Trump administration officials had long called for but that Sec. Lutnick ha
   Also: Wccftech, Bloomberg, RuntimeWire, Forbes Middle East, Townhall, RespawnFirst, The Straits Times, Silicon UK, +4 more

15. Filing: the US Commerce Department adds Alibaba's Singaporean subsidiary, Apex Enterprise Solutions, to its Entity List alongside Megaspeed and five affiliates
   Bloomberg — https://www.bloomberg.com/news/articles/2026-11-24/us-blacklists-alibaba-owned-company-in-setback-to-ai-ambitions
   Also: Reuters, Agence France-Presse, The Business Times, The North West Star, The Straits Times, Livemint

16. Singapore PM Lawrence Wong says he doesn't want Singapore used to circumvent US chip export controls, as authorities probe Megaspeed's purchases of Nvidia chips
   Philip Heijmans / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-24/singapore-won-t-be-conduit-to-skirt-us-chip-curbs-wong-says
   Also: EasternEye, AzerNews, Reuters, Financial Times, TRT World, Bloomberg, The North West Star, The West Australian

17. Filing: ex-OpenAI engineer Abdulrahman Alfozan recorded a meeting with foreign government reps and photographed a confidential term sheet with another company
   Emmy Martin / New York Times — https://www.nytimes.com/2026/11/23/technology/openai-engineer-secret-recordings.html?unlocked_article_code=1.S1E.uEk0.4ODfUv_FRPyx&smid=url-share
   A court filing said the engineer captured meetings on customers, A.I. safety and a foreign government briefing.
   Also: Business Insider, Unite.AI

18. US prosecutors say the ex-OpenAI engineer charged with bugging an exec conference room had dozens of OpenAI meeting recordings, many on possible trade secrets
   Madlin Mekelburg / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-23/openai-staffer-likely-captured-secrets-on-hidden-bug-us-says
   Also: Gizmodo, Engadget, Financial Times

19. OpenAI and Cisco launch Shirudo, an open-source runtime that helps teams protect running Linux systems without a reboot while they roll out patches
   Mike Wheatley / SiliconANGLE — https://siliconangle.com/2026/11/23/cisco-and-openai-launch-shirudo-an-open-source-infrastructure-shield-to-protect-against-ai-driven-cyberattacks/
   Cybercriminals have gained the ability to discover vulnerabilities in software and take advantage of them in seconds, and it's all thanks to artificial intelligence.
   > @openai: We're introducing Shirudo, an open-source Linux runtime allowing agents to defend systems without downtime. It lets agents write dynamic eBPF controls to shield systems from exploits, giving defenders
   > @roundtablespace: OpenAI and Cisco just open-sourced a way for AI agents to protect a live server while you wait for the patch. → Patches can take days or weeks to test and roll out. Shirudo blocks the exploit in the m
   > @notmr_pod: people don't realize how crazy this is. regular EDRs like crowdstrike, sentinelone, or elastic's watch processes, file I/O, network requests, etc and still mostly use traditional ML techniques to flag
   > @chuckrobbins: I'd bet every leader you know spent part of today thinking about how to keep up with AI-driven security threats. That's why @Cisco and @OpenAI are open sourcing Shirudo, a collaboration to help buy se
   > @gdb: a new open-source Linux runtime, built for the agentic era, to empower defenders to defend systems at machine speed without downtime:
   Also: OpenAI, Isovalent, Wall Street Journal, AIM, Linuxiac, Help Net Security, The Indian Express, The Register, +1 more

20. Sources: Anthropic and OpenAI employees warn that internal, unreleased models have achieved rapid advances in reasoning, making them unsafe to release publicly
   Madison Mills / Axios — https://www.axios.com/2026/11/24/anthropic-openai-unreleased-ai-safety-risks
   Anthropic and OpenAI are facing an increasingly urgent problem: Internal, unreleased models are becoming so powerful that many employees …
   > @jukan05: Damn, here they go again. They only went public a few days ago, and already... If this is how they're going to act, they shouldn't have gone public in the first place.
   > @shalomlipner: “Internal, unreleased models are becoming so powerful that many @AnthropicAI & @OpenAI employees no longer believe they can be safely released.” @MadisonMills22 https://www.axios.com/...
   > @berkowitzbt: Blockbuster @MadisonMills22 report, on more than two dozen sources: Internal OpenAI and Anthropic models have become so powerful — and so difficult or impossible to control in testing — that many empl
   Also: Seeking Alpha, Unite.AI, The Rundown AI

21. Meta rolls out Muse to UK adults to help with everyday tasks, the first Big Tech company to launch an AI agent in the UK; UK watchdogs have warned about agents
   Mizy Clifton / Politico — https://www.politico.eu/article/meta-ai-agent-muse-launch-uk/
   Regulators will be watching the U.K. rollout of Muse carefully. — LONDON — Meta rolled out its personal AI agent Muse …
   > @andrewdc208: For my UK followers, Muse finally here-ITS GREAT. Wd expect a huge pickup in user numbers as Muse is rolled out outside the US. My agent is already running tasks for me as I type this tweet (searching
   > @lukeknight: Meta gave us the exclusive interview with Alexandr Wang before the rest of UK media. There's something important going on here and ETN is coming for everything.
   > @ronanchamberss: Thank you to the team @Meta for giving us this exclusive on the Muse roll out in the UK - this was such a fun one. We spoke with Alex about the Muse roll out in the UK, why now works, future of META's
   > @alex_c_best: This was a long time coming (Muse in UK + Wang on @etnshow). Incredibly proud of the team here. Only on etn.
   > @etnshow: FULL INTERVIEW: Chief AI Officer at META @alexandr_wang on Muse UK Launch, Shitposting Strategy, Personal Super Intelligence, META's Role in AI Ecosystem, Working with Zuck, HRT 2015 Intern Class, Bra
   Also: Meta Newsroom, MacRumors, Reuters, T3, Finimize, BBC, The Standard, Implicator.ai, +6 more

22. Tech stocks rally as Jensen Huang returns as Nvidia CEO; the Nasdaq 100 jumped 7%, a Magnificent Seven basket rose 8%, CoreWeave 22%, Tesla 11%, and AMD 7%
   Jess Menton / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-22/stock-traders-brace-for-more-volatility-after-tech-driven-rout
   US stocks rallied, recovering from last week's brutal technology-led selloff, as the stunning return of Jensen Huang …
   > @isabelletanlee: Via @JessicaMenton: “I didn't see this plot twist coming,” said Ken Mahoney CEO of Mahoney Asset Management. “You can't even write this script. I've run out of popcorn. https://www.bloomberg.com/... [
   > @dkthomp: When AI stocks were puking last week, I said a few times, including to @FareedZakaria on CNN, that it felt wrong to declare AI a bubble just because of a few days of what seemed to me like over-panick
   > @garymarcus: Euphoria giving way to the reality of weak profitability and rising credit costs, as many tech stocks start slowly going back down. Most have had a good day but few are where they were a month ago.
   > @clkleinmonaco: 7% rallies don't happen in real bull markets. They're the classic signature of bear market bounces. #Nasdaq
   > @garymarcus: short-tern propping of the market with immense long terms costs ... to the market.
   Also: Financial Times, Bloomberg Law, New York Times, Finbold, Bitcoinist.com, Financial Times, Bloomberg, NBC News, +5 more

23. Sources: Elon Musk told staff that SpaceX is falling behind in AI, making it more lucrative to rent out computing than use it to improve SpaceX's own products
   New York Times — https://www.nytimes.com/2026/11/23/business/elon-musk-ai-anthropic-google.html?unlocked_article_code=1.SlE.aCYC.YU6IyUKPOOHb&smid=url-share
   Mr. Musk's SpaceX is renting out computing power from its data centers to competitors, including Anthropic. That's making it harder for his own A.I. effort.
   > @hesamation: SpaceXAI could have the biggest advantage by just open sourcing Grok. it was supposed to be open from day one. Chinese labs are scrambling for GPUs while Elon has so much top-tier compute renting out 
   > @elonmusk: @WR4NYGov NYT is posting the obvious as “news” 🙄
   > @angaisb_: Wait what??? SpaceXAI giving up??? That's impossible, the Elon fanboys told me Grok was improving so fast that it'd be SOTA very soon!
   > @graceihle: Anthropic is one of SpaceX's biggest rivals. It's also one of its biggest customers. Inside SpaceX's AI unit that has set off a scramble for computing power and some cutbacks, including to some of Mus
   > @wholemars: lmao Elon is so based
   Also: Fortune, WinBuzzer, Seoul Economic Daily

24. US lawmakers from both parties criticize Nvidia for reinstating Jensen Huang and say Congress must pass legislation to crack down on US chip exports to China
   Reuters — https://www.reuters.com/business/lawmakers-criticize-nvidia-decision-reinstate-huang-ceo-2026-11-23/
   US lawmakers from both parties sharply criticized Nvidia's (NVDA.O) decision to reinstate Jensen Huang as CEO …
   > @senschumer: The Trump Administration's rush to reinstate Jensen Huang underscores the need for Congress to act. Trump is putting his own financial interests and the needs of his billionaire buddies before our nat
   > @senatorricketts: Jensen Huang had multiple affairs including with subordinates and an alleged Chinese spy. His own board described his behavior as lacking “candor.” I've served on a public company board. His behavior 
   > @johncornyn: No national security risk? Based on what?
   > @repmccaul: If administration officials now believe that Mr. Huang's extramarital relationship with an alleged Chinese intelligence asset — along with Nvidia's deeply concerning sales of advanced chips to Megaspe
   > @senkevincramer: The legal and reputational risk of hiring a CEO who may very well be convicted in the United States or other nations of violating espionage and export control laws is now born by the board of Nvidia, 
   Also: United States Committee …, The Guardian, Reuters, CNBC, Semafor, Politico, Associated Press, The Hill, +10 more

25. Kalshi pauses operations in Utah, where it has 177K+ users, citing a federal court loss over a state gambling law; Kalshi also faces criminal charges in Utah
   Alixel Cabrera / Utah News Dispatch — https://utahnewsdispatch.com/2026/11/23/kalshi-blocks-operations-in-utah-legal-challenges-ongoing/
   Amid multiple legal disputes between Utah leaders and Kalshi, the prediction market platform has paused operations in the state.
   > @wallachlegal: Sounds like Let's Make a Deal. Kalshi exits Utah after losing in federal court, while its founders face 13 felony counts. And don't forget Susquehanna. Is a broader deal taking shape behind the scenes
   > @benhorney: Wowzers. Kalshi pauses operations in Utah amid a heated legal fight that saw the state file felony criminal charges against the company and its two cofounders.
   > @wallachlegal: KALSHI EXITS UTAH. After losing in federal court, and with the CFTC still unable to secure emergency relief, Kalshi has suspended operations in Utah. Its founders also face 13 felony counts. A major s
   > @andyblarsen: Just got an email from Kalshi: after criminal charges were filed against them by Utah AG Derek Brown, they've decided to “pause operations” in Utah. “This is an unfortunate outcome for the more than 1
   Also: Unchained, Salt Lake Tribune, Wired, Nevada Current, American Thinker, crypto.news, SFGATE, The Block, +3 more

26. Anthropic unveils Claude Ship, letting Claude review, fix, and approve GitHub pull requests based on team policies, in beta for Claude Team and Enterprise tiers
   Radhika Rajkumar / ZDNET — https://www.zdnet.com/innovation/claude-ship-code-how-to-try/
   Would you let a few Claude agents review and ship your code for you? — ZDNET's key takeaways
   > @claudedevs: Introducing Claude Ship (beta): Claude can review your pull requests, work on fixes, and approve the ones your team's policy allows. The goal is to help you ship code as fast as you can write it.
   > @hesamation: I know you heard this a lot, but a thousand startups just JUST DIED. like... big ones...
   > @tokengremlin: Claude writes the code, Claude reviews it, Claude approves it. What am I even here for now?
   > @addyosmani: Introducing Claude Ship! 🚀 Claude can take a PR through review, fixes and an approval decision based on your team's policy. If you've ever opened a PR, you know the flow: You open a PR and move on to 
   > @omidmogasemi: We use Claude Ship internally and it's an absolute game changer. HIGHLY recommend giving it a whirl
   Also: Claude, The Verge, Help Net Security, ITPro, SiliconANGLE

27. Supertake, which uses AI agents to turn users' market predictions into investment portfolios via Coinbase and Robinhood, raised a $20M seed led by Adjacent
   Sarah Perez / TechCrunch — https://techcrunch.com/2026/11/23/supertake-raises-20m-to-let-ai-agents-turn-your-market-predictions-into-stock-portfolios/
   AI investing startup Supertake has an interesting premise: what if your “takes” on the market could make you money without you having to pick stocks yourself?
   Also: Ventureburn

28. Researchers find two separate, unsecured databases exposing 3.5B+ combined records, login credentials, and personal documents; 1.64B relate to Chinese citizens
   Wired — https://www.wired.com/story/3-billion-usernames-passwords-and-documents-leaked-online/
   A pair of unsecured databases exposed sensitive information about hundreds of millions of people—including data that could let attackers “own” a victim's digital life.
   Also: 9to5Mac

29. How frontier AI labs and Big Tech companies are combatting rising state-sponsored espionage threats: recruiting CIA talent, limiting staff movements, and more
   Financial Times — https://www.ft.com/content/c96c40c5-6b07-4433-b65f-19105e9ccb44

30. Study: most AI deployments derive value by expanding and accelerating output rather than reducing costs, with 80% of 100 AI-built apps automating manual tasks
   Anthropic — https://www.anthropic.com/research/working-with-ai
   > @teodorio: Working inside a legacy organization as a forward deployed engineer is an eye opening experience. Tech firms have such a higher level of AI adoption due to the coding “trojan horse” and the way that t
   > @emollick: Two big points from this new Anthropic paper: 1) The most AI value comes from changing the organization 2) There is wide worker resistance to AI adoption (partially due to point 1) Changes that expand
   > @petermccrory: Companies sought to harness AI by broadening roles, like adding design and product responsibilities to engineering roles. They also redeployed employees away from automated tasks, like one company tha
   > @petermccrory: When companies reported getting value from AI, it most commonly came from business expansion, rather than cost-cutting. For example, a medical group improved service quality by using AI to give patien
   > @jamescham: A good argument for startups. And leaders able to make big changes...

31. Sources: SpaceX and Tesla are negotiating an all-stock, $3.5T merger led by two special committees of five “disinterested” directors, all with ties to Elon Musk
   Financial Times — https://www.ft.com/content/2585e45e-9133-4215-a2d8-e1275e1033b9
   Also: RTÉ, CoinGape, Times of India, Coinpedia Fintech News, Reuters

32. Xiaomi reports Q3 revenue down 5.2% YoY to ~$16.1B, its third straight quarter of decline, and net income down 68% to ~$585M, as memory shortages weigh on sales
   Bloomberg — https://www.bloomberg.com/news/articles/2026-11-24/xiaomi-s-sales-slip-after-memory-shortages-weigh-on-smartphones
   Also: Finimize, Wall Street Journal, Dow Jones Newswires

33. Novartis CEO and Anthropic board member Vas Narasimhan doubts AI will cure cancer in 5-10 years, arguing tech's “engineering mindset” overlooks human biology
   Financial Times — https://www.ft.com/content/1e5a9d70-221d-461d-ae03-dc235b1db340
   > @juliankissa: I couldn't help but think of blockbuster / netflix when I read this headline.
   > @ivinder: Of course! Cos how will then pharma sell chemotherapy and hospitals endless hospitalisation, surgeries, radiotherapy? Why will they kill their fattest cash cow?
   > @techmdai: Honest, I would do the same. Most of these companies are after stealing intellectual property and claiming it as their own. Then water marking your data. These large companies like Novartis have the c
   > @kristinahoang_: i think “cure cancer in 10 years” is a great ambition i'm super optimistic about AI in science, i think we're still underestimating how much that could change i want people building as if it's possibl
   > @righttotryguy: At a high level here is my baseline BioFOOM scenario: 1) A frontier lab throws frontier models and big boy compute at perfectly simulating a single cell. Possibly a yeast cell or @arcinstitute annual 

34. OpenRouter removes Together AI, Phala, and Novita over data policy violations; Novita says a misconfiguration sent some MiniMax requests to MiniMax official API
   Bill Toulas / BleepingComputer — https://www.bleepingcomputer.com/news/security/openrouter-drops-ai-providers-over-leaked-prompts-and-secrets/
   > @0xkydo: ZDR is an extremely tough thing to get right. I'm glad OpenRouter is making more progress on it.
   > @openrouter: @michael_chomsky To be clear: there's no evidence of an OpenRouter breach. More details here, including a tracker of all related provider incidents: https://x.com/...
   > @xpalien: Zero Data Retention only means something if every provider in the chain honors it. Dragos found months of prompt theft at AI inference providers, and OpenRouter cut 3 of them and pulled ZDR from 125 e
   > @bonellisystems: This is why companies and individuals should start using and implementing local AI.
   > @jordannanos: looks like the three providers are Atlas, GMI and Phala
   Also: Axios, The Hacker News, Notebookcheck

35. AWS debuts Strands Decider v2, a family of five open decision models based on Google's Gemma 4, ranging from 2B to 31B parameters, under the Apache 2.0 license
   Frederic Lardinois / The New Stack — https://thenewstack.io/aws-strands-decider-v2/

36. Sources: a Google product manager spent years updating Maps to better serve Palestinians in the West Bank, but Google retracted key parts after Israeli pressure
   Wired — https://www.wired.com/story/inside-googles-failure-to-make-google-maps-work-for-palestinians/
   > @wired: For Palestinians, these roads can be a matter of life or death. Google Maps could help them make safer choices. It has failed for years to do so. https://www.wired.com/story/inside- googles-failure-to
   > @wired: Routes and maps are not just about journey times for the nearly 3.5 million Palestinians in the West Bank. Drivers must navigate a growing, arbitrary system of more than 900 movement obstacles, includ
   > @wired: Google has the ability to alert checkpoints, a feature that it added to Maps in some locations around the world during the Covid crisis. It is aware of the problems experienced by Palestinian drivers 

37. OpenAI rolls out a version of GPT-6.2 Sol that is “optimized for everyday conversation” to the Chat tab for Plus, Pro, Business, and Enterprise users
   Zac Hall / 9to5Mac — https://9to5mac.com/2026/11/23/chatgpt-expands-gpt-6-2-sol-as-openai-sets-retirement-date-for-two-models/
   Also: MacRumors, Digital Trends, Windows Report, WinCentral

38. Sources: the US is investigating Iran's possible role in cyberattacks on up to 50 energy tankers via a Fortinet router flaw; Russia is also a possible culprit
   Wall Street Journal — https://www.wsj.com/politics/national-security/iran-us-cyberattack-suspect-fed78942?st=rS4p4u&reflink=desktopwebshare_permalink
   > @jasonmbrodsky: “Iran is a primary suspect in the attacks, according to the officials. Russia also is seen by U.S. authorities as a possible culprit, some of the officials said.” https://www.wsj.com/...
   > @shelbyholliday: The U.S. is investigating Iran's potential involvement in dozens of cyberattacks against energy tankers amid concerns that Tehran is widening the war with cyber ops and terror plots against Americans 
   Also: Insurance Business, Daily Mail, NewsMax.com

39. Australia-based Myriota, which provides low-cost, low-power satellite connectivity for industrial IoT, raised roughly $40M in the first close of its Series C
   Rhiannon Hoyle / Wall Street Journal — https://www.wsj.com/pro/venture-capital/australian-iot-startup-aims-to-help-bridge-the-gap-between-ai-and-the-real-world-83864d54
   Also: DealStreetAsia

40. HPE reports Q4 revenue up 50% YoY to $14.5B, above $14.3B est., and forecasts Q1 revenue above the average estimates but below the highest; HPE drops 6%+
   Dina Bass / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-23/hpe-gives-forecast-that-falls-short-of-most-optimistic-estimates
   Also: Barron's Online, Seeking Alpha, Yahoo Finance

41. Zoom reports Q3 revenue up 4.9% YoY to $1.29B, above $1.28B est., enterprise revenue up 8.6% to $805.4M, and forecasts Q4 revenue below estimates
   Brody Ford / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-23/zoom-projects-revenue-that-misses-estimates-on-stagnant-growth
   Also: Zoom Communications, Inc.

42. Dutch payment company Adyen says co-CEO Pieter van der Does plans to step down at the end of the year; co-CEO Ingo Uytdehaage will become the sole chief
   Sarah Jacob / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-23/adyen-co-ceo-pieter-van-der-does-to-retire-from-payments-firm
   Also: Adyen

43. AWS CEO Matt Garman says AI safety can't rely on an “emergency brake” and that the same engineering discipline behind decades of secure systems applies to AI
   Matt Garman / About Amazon — https://www.aboutamazon.com/news/aws/aws-ceo-ai-safety-engineering
   Also: The AI Economy

44. Filing: the US DOJ is seeking forfeiture of $1B+ in cryptocurrency stolen from Binance by hackers linked to North Korea
   Chris Strohm / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-23/us-seeks-to-recover-more-than-1-billion-from-binance-hack
   Also: US Department of Justice, The Block, Unchained, CoinDesk, NewsBTC, Reuters
