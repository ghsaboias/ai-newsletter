# Research — News Cluster

Search for news **events that occurred** between **2026-12-01 10:00 BRT** and **2026-12-02 10:00 BRT** (a 24-hour window). Produce a JSON file of verified stories with sources. An event belongs in this window if it *happened* during it — announcements, launches, deals, incidents. Articles covering the event may be published slightly after the window closes; that's fine as a source, but the underlying event must fall within it. One exception, the **agenda**: an event scheduled to happen before the next edition goes out (2026-12-03 10:00 BRT) — see the Agenda rule below.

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
- **Recency — the *event*, not the article.** The underlying event (announcement, launch, deal, signing, incident) must have *happened* within the window (2026-12-01 10:00 BRT to 2026-12-02 10:00 BRT). A fresh *article* is not a fresh *event*: a write-up published today that only repackages an older or long-known project — specs that have been circulating, a buildout already public, a deal signed weeks ago — does **not** qualify. Before you include a story, name the dated in-window event behind it; if the newest concrete event you can point to predates the window, **drop the story**. Sources published shortly after the window closes are fine, but the event must fall inside it.
- **Agenda — what happens before the next edition.** A high-profile event in your beat with a set date between now and 2026-12-03 10:00 BRT (a launch, a vote, a ruling, an earnings release, a keynote, a summit) qualifies when its latest concrete confirmation (date set, license granted, vehicle on the pad, final schedule published) falls in the window. The reader opens the edition before the event and should know it is coming. Write it as a preview: what is planned, when (with the time and timezone from the source), and what is at stake. Add `"scheduled_at"` (ISO 8601 with offset) to the story. A launch, test or vote that is the first of its kind or the next step of a story the newsletter follows is high-profile; routine ones are not.
- **Salience over beat balance.** Before you pick, ask: what in my beat will a reader who follows tech and geopolitics hear about everywhere today? Those stories go in first, whatever the sub-area. A slot left empty while such a story sits in your search results is a miss.
- **Novelty beats frequency.** Some event types happen every week: a rocket launch, a funding round, a model release, an earnings call. Their weight comes from what had never happened before, not from the type: the first catch of a rocket's upper stage, the first approval of a drug class, the first model to pass a benchmark. Judge each one by its first-ever element, put that element in the headline and the first key fact, and never file it as routine because its type is common. In the `rejected` log, a routine-looking event you dropped says why it had nothing new.
- **Sourcing — a rehash has no primary source.** If the only coverage is thin aggregators or SEO trade blogs, with no document behind it and no tier-1 confirmation, treat the item as a rehash of old news, not a fresh event: find the document or a tier-1 source, or skip it. Never let a lone aggregator write-up be the sole basis for a story.
- Every fact in `key_facts` must come from a **listed source** — one that appears in the story's `sources` array. No background knowledge, no facts from pages you visited but didn't cite. If you found a fact via a tweet, search snippet, or secondary article, add that URL to `sources`.
- `headline` and `key_facts` in English.
- The previous edition's headlines are listed at the end of this prompt. Skip stories already covered unless there's a genuinely new development.

## Source of truth

Every story is about something a party did, said or published, and that act left a document: the release, the filing, the paper or model card, the ruling, the transcript, the principal's own post. Daily Journal calls it the story's **primary source**, and the page the newsletter links to is published with it. Coverage is how you find a story and judge its weight. The document is where its facts come from.

For each story on your final list (not for the candidates you drop), find that document, open it and write the key facts from what it says: its numbers, its wording, its dates. Coverage then adds what the document cannot say: reaction, context, what others found out. Where the two disagree, the document wins. If you could have written a story's facts without opening its document, this step failed.

Some facts are born in a newsroom: an exclusive built on unnamed sources, or on a document the outlet obtained and did not publish. That report is then the primary source, credited to the outlet. And some stories have no document yet: leave `primary_source` empty, say why in `primary_source_note` and keep the story on tier-1 coverage. Coverage of a document that exists elsewhere is never the primary source.

The platform defines this once, in `/Users/guilherme/daily-journal-platform/.claude/skills/source-of-truth/SKILL.md`: what counts in the hard cases (its opening principles and "Anti-patterns"), the entry's fields and how publishers are named ("JSON shape"). Read those parts before you start on the documents. Its Steps and Write sections drive a CLI for news already on the site; they don't apply to research, which writes to its output file and nowhere else.

Reading seven documents can crowd your context. You may hand a story's document to a sub-agent (one per story, `model: "haiku"`): give it the story, the coverage URLs and this section, and take back the `primary_source` entry and the facts with their excerpts.

## Tools

| Tool | Use for |
|---|---|
| `exa_search` | Best for dated news. Use single-topic queries — multi-topic loses focus. Set `startPublishedDate`/`endPublishedDate` for date scoping. Pass `contents: {text: true}` to get full article text inline — avoids a separate fetch. |
| `exa_get_contents` | Fetch full text from URLs you already have (e.g. from tweets, press releases, or a source you want to read in full). Pass an array of URLs. |
| `bash` with `hf <url> --text` | Reading a document the Exa fetch can't: the blocked hosts below, PDFs, JS-rendered pages. `--head N` caps the output. `hf <article-url> --links --offsite` lists the links an article cites, which is usually where its document is. |
| `bash` with `bird search "query"` | X/Twitter. Use specific terms or `from:` queries — broad queries return noise. |
| `bash` with `bird read <url>` | Fetch full tweet text. |

**Do NOT fetch these domains with Exa** (blocked/paywalled — use `exa_search` snippets for coverage; when a story's document lives on one of them, read it with `hf`):
reuters.com, bloomberg.com, axios.com, cnbc.com, politico.eu, seekingalpha.com, businessinsider.com, wired.com, business-standard.com, datacenterdynamics.com, etnownews.com, archynewsy.com, wccftech.com, openai.com, cybernews.com, coindesk.com, appleinsider.com, aninews.in


## Workflow

1. Check the previous edition headlines at the end of this prompt.
2. **Landscape scan**: Review the Techmeme scan, then run 5 searches to fill gaps. One of the 5 is the **agenda search**: what in your beat is scheduled between now and 2026-12-03 10:00 BRT. Stop searching.
3. **Pick your 7 stories.** From what you found, choose 7. This is your final list — do not add stories after this point.
4. **Go to the documents**: for each story on the list, find and open its primary source and take the facts from it (Source of truth, above). Fetch coverage only where the document leaves a gap.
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
          "excerpt": "The passage that supports the fact: quoted from the document when the fact comes from the primary source; a search snippet is fine for coverage"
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
      "primary_source": [
        {
          "url": "https://...",
          "title": "The document's own title",
          "publisher": "Who issued it",
          "summary": "Em português: o que o documento diz, com os números dele",
          "type": "press_release",
          "published_on": "YYYY-MM-DD"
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

**Story fields**: `id` (unique kebab slug), `headline` (<100 chars), `key_facts` (3-8 sourced facts, each with `source_url` pointing to a listed source and `excerpt` with the supporting text), `sources`, `category` (1-3 from: technology, science, world, economy, finance, business, politics, brazil, sports, entertainment), `entities` ({organizations, people, places} — named entities from sources only). Optional `scheduled_at` (ISO 8601 with offset) for an agenda story that hasn't happened yet. `primary_source`: the story's document or documents in the platform's shape, usually one, ordered by primacy. Its `summary` is in Brazilian Portuguese, in the document's voice, and opens with the figures the story stands on, because the site keeps the first 600 characters as checked facts whenever it regenerates the page. `type` and `publisher` as the skill defines them, `published_on` read from the document, and each entry's URL also listed in `sources`. `primary_source_note`: only when `primary_source` is empty, why.

**`rejected`**: every story you considered and left out — anything in your beat that showed up in the Techmeme scan or your search results with real coverage. One line of reason each. It is how a missed story gets diagnosed later, so be specific.

**Source fields**: `url`, `outlet`, `title` (tweets: "Tweet by @handle: [first 80 chars]"), `published_at` (YYYY-MM-DD, fallback today), `image_url` ("" if unavailable), `type` (news_article|tweet|blog_post|paper|press_release|video|government_filing).

---

**Date:** 2026-12-02
**Research window:** 2026-12-01 10:00 BRT → 2026-12-02 10:00 BRT (24h)
**Agenda horizon (next edition):** 2026-12-03 10:00 BRT

**Previous edition headlines (2026-12-01 — skip unless genuinely new development):**
- anthropic-lattice-cryptography-papers-ml-kem-galactic-attack: Anthropic publishes Claude-found attack on post-quantum encryption; experts call it 'galactic'
- anthropic-delays-pretraining-amodei-rsi-speed-limit: Anthropic delays next model's pretraining to January; Amodei proposes AI self-improvement limit
- openai-limits-superintelligence-september-training-pause: OpenAI proposes caps on superintelligence, reveals it paused training of top models in September
- openai-struggles-close-20b-round-1-25t-ipo-2027: OpenAI struggles to close a $20B round at $1.25T and pushes its IPO to 2027, FT reports
- cursor-becomes-grok-build-spacexsi: SpaceX retires the Cursor brand: the coding app becomes Grok Build, rewritten from scratch
- valve-cancels-steam-next-fest-ai-game-glut: Valve cancels February's Steam Next Fest as a flood of AI-aided games clogs reviews
- apple-481-trade-secrets-openai-amended-complaint: Apple says OpenAI stole at least 481 trade secrets, up from 104, in amended lawsuit
- nvidia-kyber-galaxy-space-vera-rubin-spacex-2027: Nvidia unveils Kyber Galaxy, a Vera Rubin system built for orbit with SpaceX, launching in 2027
- jensen-huang-house-closed-door-interview-dec-1: Jensen Huang faces House panels behind closed doors today after GOP drops the Intelligence Committee
- megaspeed-records-13bn-nvidia-alibaba-nyt-warning-signs: Megaspeed records show $13.3B in Nvidia hardware deals, including $2.12B Alibaba deposit
- china-export-controls-legged-humanoid-robots-dec-29: China imposes first export licenses on large legged and humanoid robots, from December 29
- nscale-3bn-china-compute-deals-tencent-bytedance-ipo: IPO-bound Nscale has ~$3B in undisclosed compute deals with Tencent and ByteDance, FT reports
- malaysia-asks-us-nvidia-chip-importer-list: Malaysia asks the US for a list of Nvidia chip importers, saying it can't enforce curbs without it
- spacex-bloom-energy-4-3gw-fuel-cells-starbase-data-center: SpaceX plans 4.3 GW of Bloom fuel cells to power its $24B Starbase AI compute site
- iran-irgc-three-tankers-mines-hormuz-data-center-threat: Iran says three tankers hit mines leaving Hormuz; it threatens US data centers if war resumes
- russia-daytime-mass-missile-strike-kyiv-uk-residence: Russia hits Kyiv in a rare daytime missile barrage, killing four and damaging UK envoy's home
- estonia-closes-russia-border-six-months-sabotage: Estonia seals all land crossings with Russia for at least six months after sabotage plots
- canada-government-ai-enabled-cyber-intrusion-services-offline: Canada detects AI-enabled hacking of government networks and may take services offline
- south-korea-november-exports-double-record-trillion: South Korea's exports double to a record $121.6B as it becomes the fourth $1T exporter
- euro-zone-inflation-eases-3-7-ecb-hike-priced: Euro zone inflation eases to 3.7% but markets still see a December ECB rate hike
- senate-democrats-leader-vote-schumer-van-hollen: Senate Democrats vote today on Schumer or Van Hollen to lead their new majority
- kim-jong-un-arrives-beijing-first-state-visit-44-years: Kim Jong-un arrives in Beijing by armoured train for first state visit to China in 44 years
- nvidia-compliance-chief-reports-to-huang-fleet-intelligence: Nvidia's new compliance chief will report to Huang and the board; non-US neoclouds must use Fleet Intelligence
- us-warns-companies-chinese-decrees-heightened-risks: US warns companies that six Chinese decrees could punish firms that follow US law or move supply chains
- sarkozy-libya-appeal-conviction-upheld-five-years: Paris appeals court upholds Sarkozy's conviction in Libya campaign-financing case
- apple-siri-ai-news-publisher-deals-revenue-pool: Apple signs news publishers for Siri AI answers and will pay them from a revenue pool
- israel-approves-gaza-stabilization-force-pilot-january: Israel approves a pilot of the international stabilization force in Gaza, with troops expected from January
- eisenkot-breaks-likud-talks-opposition-deals-dec-6-deadline: Eisenkot breaks off talks with Likud, announces opposition deals and speaks to Trump before Dec 6 deadline
- nuvacore-series-a-coatue-arm-cpu-2-2b: CPU startup Nuvacore finalizes a $200M+ Series A led by Coatue at a $2.2B+ valuation
- uk-burnham-frontier-ai-human-control-cabinet-committee: UK PM Burnham warns frontier AI could outpace human control and creates a Cabinet committee
- nvidia-nemotron-4-open-models-gtc-washington-foxconn-houston: Nvidia unveils Nemotron 4 open-weight frontier models at GTC Washington; Foxconn to build systems in Houston
- ultramob-italian-government-spyware-apple-app-store: Italian government spyware 'UltraMob' sat on Apple's App Store for six months, researchers say

**Pre-research scan** (Techmeme, fetched once for all three clusters — review before searching):

# Techmeme — 45 stories

1. House Rep. Greg Meeks says Jensen Huang admitted under oath before Congress that some Nvidia AI chips were “diverted to China”, reversing years of denials
   Mackenzie Hawkins / Bloomberg — https://www.bloomberg.com/news/articles/2026-12-02/jensen-huang-admits-nvidia-ai-chips-were-diverted-to-china
   Nvidia Corp. Chief Executive Officer Jensen Huang acknowledged under oath that his company's highly prized AI chips …
   > @firesidealpha: JUST IN: Jensen Huang revealed the White House asked Nvidia for a ballroom donation, and the H200 China approval came within months of its $25 million gift Rep. Gregory Meeks (D-N.Y.), Ranking Member,
   > @lithos_graphein: People on the TV are treating these chips like nuclear warheads, as if one slipping through is a catastrophe. But one GPU doesn't build anything. Today's frontier models train on 100,000 or more.
   > @firesidealpha: JUST IN: Rep. Gregory Meeks reveals Jensen Huang never invoked executive privilege, he just “didn't remember a lot of things” Rep. Gregory Meeks (D-N.Y.), Ranking Member, House Foreign Affairs Committ
   > @barbaracomstock: Huang could turn over his devices and see what info can be recovered 👇
   > @sethabramson: I thought perhaps Trump had committed the enumeratedly impeachable offense of Bribery, which is explicitly something the Constitution tells us means a president must be removed from office. But it loo
   Also: New York Times, CNBC, Engadget, Barron's Online, Digit, Reuters, Forbes, AIM, +4 more

2. US lawmakers: Jensen Huang said Alice Huang had “unmonitored access to his devices in China” on at least one occasion and he failed to answer basic questions
   Bloomberg — https://www.bloomberg.com/news/articles/2026-12-01/nvidia-s-jensen-huang-arrives-on-capitol-hill-for-questioning
   Nvidia Corp. Chief Executive Officer Jensen Huang demonstrated a “willful blindness” toward national security …
   > @shashj: “Mr. Huang stated he was not aware that Chinese intelligence was interested in his technology” 😐
   > @lrozen: “There is no chance that Jensen did not anticipate that Congress would ask him how many chips Nvidia sold to Megaspeed—that is literally the #1 fact that Congress needs an answer to. ...Jensen previou
   > @jchengwsj: “1. Jensen Huang Could Not Recall Key Details About the Business He Built and Currently Runs: Mr. Huang has had 27 days to prepare for this transcribed interview.” https://foreignaffairs.house.gov/ ..
   > @jchengwsj: “3. Not Qualified to Make National Security Judgements for USA: Mr. Huang stated he was not aware that Chinese intelligence was interested in his technology. He was not aware of public FBI warnings re
   > @jchengwsj: “4. Jensen Finally Admits AI Chip Diversion Exists: Mr. Huang stated that he had seen reports that chip smuggling had occurred, and that he did not deny it...This is a shift from when he stated in 202
   Also: Republican Foreign …, Semafor, Bloomberg, The Guardian, New Yorker, The Peninsula Newspaper, Issues & Insights, The Straits Times

3. US House lawmakers say they were unsatisfied with Jensen Huang's answers after 11+ hours of questioning under oath; Huang did not invoke the Fifth Amendment
   Ayah Ali-Ahmad / The Washington Sun — https://www.washingtonsun.com/congress/house-lawmakers-unsatisfied-jensen-huangs-interview
   Nvidia CEO Jensen Huang showed “a willful blindness to the crossroads of national security and his chips,” Rep. Brian Mast (R-Florida) …
   > @macfarlanenews: GOP chairman: “Jensen Huang has been very naive”
   > @mepfuller: If you think “naive” is the best way to describe Huang's attitude about China getting its hands on Nvidia's chips, a certain word comes to mind...
   > @denisewu: Ouch 😱 “Alarming, he claimed to have no knowledge of the CCP's genocide in Xinjiang were the government is using for labor and ‘reeducation’ camps to oppress Uyghurs.” 🤥🤥🤥 big fat lie, Jensen knows ve
   > @michael7ucci: MUST READ: Every single word of this from @RepMoolenaar 👇 Jensen is either lying, or he knows literally nothing about the existential threat that faces the USA and Nvidia itself. I think Jensen's tell
   > @paulmozur: Interesting to hear Jensen Huang deny any knowledge of the situation in Xinjiang. We put the question to Nvidia more than a half-decade ago, when their chips showed up in a data center processing surv
   Also: The Verge, Business Today, Yahoo Finance, Livemint, Newser, South China Morning Post, Seeking Alpha, Implicator.ai, +5 more

4. Jensen Huang says he didn't give sensitive information to alleged Chinese spy Alice Huang, in prepared remarks during a closed-door House hearing
   Financial Times — https://www.ft.com/content/b13343d9-0394-4a01-b904-4ac3cb0236a7
   Nvidia chief to tell US Congress he did not believe the woman he had an affair with was an intelligence asset
   > @amitisinvesting: $NVIDIA JENSEN HUANG FULL STATEMENT:
   > @lawofruby: “At least once, Alice Huang had unmonitored access to his devices in China, including a smartphone and PC, which held sensitive nonpublic NVIDIA business information.” That's what House Foreign Affair
   > @leomschwartz: If Jensen Huang is to be believed, according to House members who interviewed him today, the Nvidia CEO doesn't recall or wasn't aware of: - How many chips Nvidia sold to Megaspeed, one of its largest
   > @rainbow_girl29: @leomschwartz So maybe dude doesn't deserve job of CEO if he is deaf, dumb and blind about what Nvidia has been up to. Thought he was a genius??
   > @edzitron: Oh what a guy's meant to know EVERYTHING? A guy who's renowned for being a micromanager is meant to know some fairly obvious details? What else do you want? Him to not leave his phone with someone tha
   Also: CNBC, Wccftech, Wall Street Journal, Mediaite, Business Insider, BBC, The Verge, Semafor, +3 more

5. Prepared remarks: Jensen Huang says Nvidia complied with all US export controls and “Megaspeed did not divert chips to China, to the best of my knowledge”
   Punchbowl News — https://punchbowl.news/2026-12-01-statement-of-jensen-huang/
   1 Statement of Jensen Huang Chairman Mast, Ranking Member Meeks, Chairman Moolenaar, Ranking Member Khanna …
   > @leftcoastbabe: Note, many of these are GOP members of Congress. And it begs the question.. He's supposedly so smart that the US economy actually needs him to be Nvidia's CEO. How can Huang be that STUPID? https://ww
   > @anaswanson: In testimony Tuesday, Jensen Huang claimed not to know details about Megaspeed including who their anchor customer was or the amount of chips they purchased from Nvidia, according to lawmakers. He was
   > @atrupar: Trump blames you know who for Jensen Huang philandering with an alleged spy 👇 FOX NEWS: How do you prevent another thing like this from happening? TRUMP: This was going on during the Biden administrat
   > @realvictorbout: No charges have been brought against Huang, but he continues to be suspected... This isn't related to the fact that someone is engaging in stock market games with NVIDIA shares, is it? https://www.blo
   > @dareasmunhoz: Some key uses of the words “believe” and “best of my knowledge” here Also, HUANG making it clear the US gov did not provide a defensive briefing In his stmt HUANG is standing by his belief that it's i
   Also: Bloomberg, Los Angeles Times, Mashable, Ars Technica, The Verge, The National, New York Times, Mirror, +1 more

6. House Foreign Affairs Chairman Rep. Brian Mast accused Jensen Huang of “willful blindness” on US national security and Nvidia chips during his Tuesday testimony
   Dan Mangan / CNBC — https://www.cnbc.com/2026/12/01/jensen-huang-had-willful-blindness-on-chips-and-national-security-gop-rep-says-after-nvidia-ceo-testimony.html
   > @firesidealpha: JUST IN: Rep. Brian Mast reveals Jensen Huang came in calling chip smuggling “Chinese propaganda” and left admitting diversion happened Chairman of the House Foreign Affairs Committee: “Chip smuggling
   > @firesidealpha: JUST IN: Rep. Brian Mast says that even after admitting smuggling was going on, Jensen Huang told Congress he would still sell Blackwells to China if Washington allowed it Rep. Brian Mast (R-Fla.), Ch
   > @eleanor_mueller: House Foreign Affairs Chair Brian Mast tells reporters that he has not gotten all the answers he wants from Nvidia's Jensen Huang, even after more than 10 hours of questioning. “To have the responses 
   > @lrozen: In the weird permission structure we usually see between House Republicans, Fox/Hannity, and Trump, and some Trump policy decision like putting Jensen Huang back in at Nvidia, does something seem to h
   > @atrupar: Rep. Brian Mast on Jensen Huang: “He is the Babe Ruth of this ... I thank God that Jensen Huang and Nvidia are an American company”
   Also: Semafor, NBC News, PC Gamer, Macau Business, Politico, ANI News

7. Rep. Ro Khanna says Jensen Huang told lawmakers during his 12-hour Tuesday testimony that JD Vance called Nvidia's board to convince them to reinstate Huang
   Avery Lotz / Axios — https://www.axios.com/2026/12/02/vance-huang-nvidia-congress-interview-khanna
   > @amy_siskind: Some updates from Jensen Huang's 11 hour testimony today: * Huang said someone in Trump's circle asked for the $25 million ballroom donation * Huang left his cell phone in the room with A. Huang when 
   > @daviddunn177: Jensen Huang testified to Congress today that JD Vance was the person who called Nvidia's board and convinced them to reinstate Jensen Huang as CEO. Congressman Ro Khanna now says, “The vice president
   > @marionawfal: 🇺🇸 Ro Khanna says Jensen told Congress that JD Vance personally called Nvidia's board to bring him back Jensen sat through about 12 hours of closed-door questioning Tuesday, and Khanna says the bigges
   > @reprokhanna: I just got out of an 11-hour hearing with Jensen Huang. He confirmed JD Vance called him and offered to tell NVIDIA's board to reinstate him and that he was not a threat. The White House also solicite
   > @karlykingsley: Jensen Huang testified to Congress today that JD Vance convinced Nvidia's board to reinstate him as CEO. The Vice President is nothing more than a sellout tech bro puppet.
   Also: Fortune, South China Morning Post, Associated Press, ANI News, USA Today, Nikkei Asia, Techstrong.ai, RuntimeWire

8. Trump praises Jensen Huang's testimony, saying “he'll be questioned for a few days” and “assuming everything's OK, we have to let him get back to business”
   Bloomberg — https://www.bloomberg.com/news/articles/2026-12-01/trump-urges-congress-to-allow-huang-to-get-back-to-business
   > @yahoofinance: Trump says he read Jensen Huang's statement and found it “very truthful.” He also said Huang is “the Babe Ruth of that world.”
   > @acyn: Trump on Jensen Huang: I stopped a market collapse. He's Babe Ruth. I didn't want a foreign country getting him. China could... We have to let him get back to business.
   > @curtishouck: .@JacquiHeinrich: “Jensen was testifying on the Hill this morning, and he released an opening statement. And he said that he didn't know that Alice Huang was a spy, and he never received a defensive i
   > @drhoosierhermit: At the White House today, President Trump said Huang's opening statement sounded “very truthful,” while suggesting that scrutiny over the CEO should subside if he is cleared of wrongdoing. “He'll be q
   > @theinsiderpaper: BREAKING - Trump says Huang statement to Congress sounded ‘very truthful’ https://insiderpaper.com/...
   Also: El País, Semafor, France 24, Reuters

9. AWS launches Greenlight, an automated reasoning service that turns business rules into formal logic and blocks AI agents' actions that break them, in preview
   Mark Sullivan / Fast Company — https://www.fastcompany.com/91649738/amazon-thinks-math-can-solve-ai-agents-biggest-problem
   Large language models are probability engines, predicting the most likely next word in a sentence or number in a sequence.
   Also: Help Net Security, About Amazon, IEEE Spectrum, The New Stack, The Register, Amazon Web Services, Fortune, GeekWire, +2 more

10. Amazon releases Ergo, a 1.1T-parameter open-weight MoE model it says ranks first or second among open models in coding, at $1/1M input and $3/1M output tokens
   Will Knight / Wired — https://www.wired.com/story/amazon-says-its-open-weight-ergo-ai-model-is-the-most-capable-to-date/
   Ergo gives the US a homegrown open-weight model to compete with both China and proprietary AI labs.
   > @jeffbezos: Ergo is a new open model from Amazon. 1.1 trillion parameter mixture-of-experts model, 55 billion active parameters per token. Fine-tune it, modify it, and build it into your commercial products. Run 
   > @artificialanlys: Amazon Ergo is the new leading US open weights model. Ergo scores 38 on the Artificial Analysis Intelligence Index and is 1.1T parameters (55B active) Key takeaways: ➤ A large 7-point lead among US op
   > @thezachmueller: Well hello what are you Apache-ish ($20M within 12 months needs Amazon agreement to do inference or fine-tune as a service) And fine tunes need guard rails, risk statements for users, etc. Overall not
   > @pabbeel: Introducing Amazon Ergo, available today: Blog: https://www.aboutamazon.com/ ... Weights: https://huggingface.co/...
   > @newyorkshade: Oh so this is why Dario and Sam Altman want to regulate their competition into the dirt. Bezos was dropping an open-weight model, which means, if effective, OpenAI's and Anthropic's moats could disapp
   Also: About Amazon, TechCrunch, CoinDesk, Amazon Web Services, CNBC, Reuters, Business Today, Business Standard, +4 more

11. AWS plans to move its analytics portfolio onto open-source database DuckDB, starting with Amazon Athena, three months after acquiring DuckDB developer DuckLabs
   Paul Sawers / The New Stack — https://thenewstack.io/aws-duckdb-athena-redshift-emr/
   Amazon's cloud computing subsidiary has announced a major overhaul of its analytics portfolio, betting that the rise of AI agents …
   > @chrismunns: The DuckDB acquisition by AWS will likely go down as the second most successful acquisition behind Annapurna, and slightly ahead of Biba/Cloud9.
   > @quinnypig: @ducklabs_com DuckDB SQL is now the universal dialect for analytics across AWS. Does it have TXT records as native types? What about “binary blobs containing SQLite files?” “I do not like that man,” t
   Also: About Amazon, Amazon Web Services, The Register, AIM, GeekWire, SiliconANGLE

12. AWS says it has the “world's largest fleet of Nvidia GPUs”, plans to add 2M more by the end of 2028, and is installing an AI chip every 14 seconds
   Georgia Butler / DatacenterDynamics — https://www.datacenterdynamics.com/en/news/aws-to-deploy-two-million-additional-nvidia-gpus-in-next-two-years/
   > @edzitron: The tech industry is run by brainless hoarders https://www.businessinsider.com/ ... [image] [embedded post]
   Also: Bloomberg

13. Amazon unveils Trainium3SR, pairing Trainium3 with an SRAM-based chip, which lets a version of its Ergo model hit up to 2,200 tokens/second, in limited preview
   Ina Fried / Axios — https://www.axios.com/2026/12/01/amazon-ai-price-wars-ergo-open-weight-model
   > @jeffbezos: Trainium4 on track for 10x the compute, 5x the memory bandwidth, and 2x the memory capacity of Trainium3. People are a little sleeping on our silicon business. Think they'll be surprised. (3 of 4)
   > @eliant_capital: A lot of people are going to overanalyze this, but my sophisticated investment framework suggests that Bezos tweeting about Amazon means you should probably be max long
   > @rauchg: 🇺🇸 is so back! Top-tier work and contribution by @amazon
   > @southernvalue95: Bezos on $AMZN silicon: “People are a little sleeping on our silicon business. Think they'll be surprised.”
   > @jeffbezos: High-performing US open-weights model. Compared to all open models, it's #1 or #2 on benchmarks. Running on Trainium3 alongside the new Trainium3SR SRAM-based decoding chip, Ergo delivers 2,200 output
   Also: About Amazon, Decrypt, Livemint, Neowin, AIM

14. A White House official says Howard Lutnick will testify on Nvidia before the Senate Banking Committee after Chair Tim Scott threatened to “compel” him to appear
   Politico — https://www.politico.com/live-updates/2026/12/01/congress/white-house-says-lutnick-will-testify-on-nvidia-after-gop-outrage-01188114
   A White House official said late Tuesday that Commerce Secretary Howard Lutnick will testify before the Senate Banking Committee …
   > @megkinnardap: WASHINGTON (AP) — White House says Commerce Secretary Lutnick will testify before Congress on Nvidia after GOP chair threatens subpoena.
   > @yashar: Important to note that Tim Scott is up for re-election in 2028. (Also, Lutnick is now testifying)
   > @eleanor_mueller: “Lutnick's team has only communicated to the Banking Committee he would NOT testify on December 10th,” a Banking Committee spokesperson tells me. “There has been no communication to the contrary.” “It
   > @chueyburns: An uncharacteristically critical statement from Banking Chair Tim Scott on Lutnick: “His refusal to appear next week is troubling and potentially telling” and that he is prepared “to compel him” to te
   > @ashleyrgold: TO RECAP LUTNICK TESTIMONY DRAMA: @SenJohnKennedy told reporters on the Hill Lutnick pulled out of testifying about Commerce's role in Nvidia/Megaspeed We @semafor reported WH specifically told Lutnic
   Also: Reuters, The Daily Beast, Raw Story, Washington Post, The Washington Sun, New York Times, CNBC, Fox News, +11 more

15. Sources: Nvidia General Counsel and SIA board member Tim Teter, due before Congress Wednesday, helped direct a ~$10.5M lobbying push for US chip sales to China
   Isabel Vincent / CBS News — https://www.cbsnews.com/news/nvidia-tim-teter-china-chip-sales-lobbying/
   > @joshtboswell: Nvidia's “bulldog” lawyer Tim Teter ran a $10 million lobbying push for chip sales to China, overruling national security concerns. He allegedly “unloaded” on one official as “un-American” for questio
   Also: CNN, Reuters, New York Times, Financial Times, Fox News, Hindustan Times

16. US Secretary of State Marco Rubio says the possibility that Nvidia chips were diverted to China is a national security concern that should be investigated
   Magdalena Del Valle / Bloomberg — https://www.bloomberg.com/news/articles/2026-12-01/rubio-says-possible-nvidia-chips-diversion-should-be-probed
   Also: Coinpedia Fintech News, CBS News, NTD, Ukrainian National News, The Tech Portal

17. Sources: Nvidia's supply chain faces worse-than-expected disruption from new US export controls, as checks for China-bound chips and servers stall shipments
   Nikkei Asia — https://asia.nikkei.com/business/technology/tech-asia/nvidia-s-ai-supply-chain-stretched-to-limit-by-latest-us-export-controls
   > @iancutress: Reading through these supposed @NVIDIA leaks on its supply chain. An AI report looks like a hit piece - it extrapolates a lot and interprets things very badly. Anyone unfamiliar with semis would assum
   > @yuda_nikkei: Nine of 10 major Nvidia server suppliers tracked by Nikkei are running negative free cash flow. Now new U.S. export controls are forcing shipment delays and additional compliance checks across an alre

18. Sources: Tencent, Alibaba, and ByteDance shift some of their 2027 Nvidia chip lease and purchase budgets to local suppliers as US tightens remote access rules
   Reuters — https://www.reuters.com/business/retail-consumer/tencent-alibaba-bytedance-shift-nvidia-budgets-domestic-chips-after-us-curbs-2026-12-02/
   Tencent (0700.HK), Alibaba (9988.HK) and ByteDance are redirecting part of their 2027 budgets for Nvidia chips and computing services …
   > @lauriechenwords: The companies have yet to decide how much spending to reallocate as they await clarity on how aggressively Washington will enforce the new rules. Alibaba will increase spending on its in-house chip un
   > @tobitac: Chip firms fund R&D from revenue, thus this is a loss for Nvidia R&D and a boost for the chip R&D of its Chinese competitors. Depending on how far this goes and how this plays out (and I suspect that'
   > @lauriechenwords: - Tencent originally planned to spend $4.2bn on renting and buying overseas Nvidia chips next year - Alibaba, which planned to spend more on overseas compute than Tencent, is also redirecting budget t
   Also: Semafor, Finimize, Times of India, Hindustan Times

19. Jensen Huang's return is unlikely to help China overcome severe AI constraints, exacerbated by new US remote access rules, as Congress moves for tougher curbs
   Chris Miller / New York Times — https://www.nytimes.com/2026/12/01/opinion/international-world/china-ai-jensen-huang-nvidia.html?unlocked_article_code=1.U1E.ogAt.NU6-2Cr29ccY&smid=url-share
   > @crmiller1: “At Nvidia, Jensen Huang may be back. For China's tech companies, the most important question is whether his support for China's A.I. ambitions returns with him.” My latest in @nytopinion https://www.
   Also: The Guardian, The Observer

20. Warren Buffett, who long shunned tech stocks before approving a $1B Apple bet in 2016 that Berkshire built into a stake worth $175B+ by late 2023, dies at 96
   Jason Zweig / Wall Street Journal — https://www.wsj.com/finance/investing/warren-buffett-the-oracle-of-omaha-dies-at-96-16de725d?st=xqUFdp
   Over a career that spanned decades, the legendary investor made himself into a ‘learning machine’
   > @tim_cook: Warren Buffett was one of a kind. He believed in Apple when others didn't, and was a man of extraordinary wisdom, kindness, and integrity. We will miss him greatly, and may he rest in peace.
   > @johnternus: Warren was the kind of leader all of us aspire to be like. Thoughtful, kind, curious, and always determined to do the right thing. He will be missed by so many around the world.
   > @marcos_galperin: Warren gave us a lecture at Stanford back in 1999 and was an inspiration for me to start Mercado Libre. I love this story from Brian Chesky about him. I believe it depicts him really well.
   > @manmohitsandhu: Apple only puts someone on its homepage when it really matters. Steve Jobs got the fullest tribute in 2011. A simple photo and “1955-2011” that stayed up for days, followed by anniversary takeovers an
   > @laurengoode: Hard not to see Warren Buffett's passing on the same day of Jensen Huang's congressional hearings as the end of one era of capitalism and the incipience of a new one. Buffett famously said, “We can af
   Also: CNBC, Bloomberg, Business Today, 9to5Mac, Bloomberg, New York Times, Bloomberg, Reuters, +22 more

21. Sources: OpenAI is on track to burn $45B in cash in 2026, up ~80% from projections, and $40B in 2027, and expects $35B in 2026 revenue, up 16% from projections
   The Information — https://www.theinformation.com/articles/openai-expects-cash-burn-surge-45-billion-year-forecasts
   OpenAI's spending accelerated sharply in the second half of 2026, putting the AI company on track to burn $45 billion in cash …
   > @_pheebini: NEW: More OpenAI financials — $45B cash burn this year, $40B next year — >$100B cash on hand @ end of Q3 With @jemimacmcevoy @validapau @theinformation: https://www.theinformation.com/ ...
   > @validapau: OpenAI is expected to burn 45B this year and 40b next year. The 2026 burn is *80%* higher than previous projection, as spending jumped in the H2. Vacation scoop carried by the 🐐@_pheebini @jemimacmcev
   > @dummerspast39: OpenAI might genuinely be done. They will burn $45 billion in cash this year, 80% more than they planned themselves. Last quarter alone they lost $13.5 billion. That is more than Anthropic has lost in
   > @amir: 🔥openai's higher-than-expected cash burn, esp when compared with Anthropic's relatively efficient operations, will make it harder for openai to raise more capital or go public at its current $1t -plus
   > @lidaosen: Everyone in the replies is guessing which tech giant or sovereign fund steps in to bail out OpenAI. That misses the real collision on the semiconductor tape. Anthropic banking $100B+ in last month's I
   Also: Bloomberg, Reuters

22. Filing: OpenAI Foundation held rights to $26.8B in for-profit OpenAI shares and $140.2B in OpenAI equity at end of 2025, making it the largest US charity
   Theodore Schleifer / New York Times — https://www.nytimes.com/2026/12/01/technology/openai-foundation-largest-charity.html?unlocked_article_code=1.U1E.iTa7.aKVtgREELMc6&smid=url-share
   > @ronanchamberss: AI lab CEO competition on who can create the biggest charity is a great thing
   > @christopherrufo: If OpenAI and Anthropic have the same funding priorities as George Soros and Mackenzie Bezos, it's going to be a big problem. Turbowokeness on the horizon.
   > @teddyschleifer: NEW — The OpenAI Foundation has $167 billion in assets, according to a tax filing obtained by The New York Times. It's the largest public charity in America. https://www.nytimes.com/...
   Also: AIM

23. Google unveils Favorites, combining Preferred Sources in Search and Follows in Discover, and starts showing clicks from Search AI features in Search Console
   Sarah Perez / TechCrunch — https://techcrunch.com/2026/12/01/google-expands-its-tools-for-publishers-as-search-traffic-dries-up/
   Earlier this summer, Google gave online publishers what it hoped would be a new way to fight AI-driven traffic losses …
   Also: Google, The Verge, TechRepublic, Android Central, Storyboard18, Business Insider, iClarified, Social Media Today

24. Meta's Muse Charm review: good with agentic tasks and social media, but can't make calls, needs a strong connection, and adds little over Muse's watch app
   Mark Gurman / Bloomberg — https://www.bloomberg.com/news/articles/2026-12-01/meta-muse-charm-review-299-ai-gadget-is-poised-to-rival-smartphone?accessToken=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzb3VyY2UiOiJTdWJzY3JpYmVyR2lmdGVkQXJ0aWNsZSIsImlhdCI6MTc5NjE0NjUyNywiZXhwIjoxNzk2NzUxMzI3LCJhcnRpY2xlSWQiOiJUUEROQlVWVFREMTMwMCIsImJjb25uZWN0SWQiOiJDNEVEQ0FFMUZBMDU0MEJFQTI0QTlGMjExQzFFOTA4MCJ9.nZayD6syCCt4mGJccgQ-YaznxTsEzVa0Wz_jhUbNCoM
   New $299 gadget goes on sale via the Muse app, launches in stores Thursday. — The biggest technology companies are racing to build …
   > @firstadopter: Every morning on my walk to get coffee, I talk to my OpenAI Dot through my AirPods. It already works very well for getting news/information and going through analyst note emails. This is clearly the f
   > @parkerortolani: Totally convinced that Charm is a reworked version of the scrapped Meta smartwatch Bloomberg leaked years ago. Was canned in 2022. Has the same shape and notch. The software looks perfect for a watch 
   > @slotkinjr: a sneak peek of the “dedicated AI device” that will win by net sales numbers [Picture of iPhone]
   > @viticci: However, I would love to fix an issue that prevents MacRemote from connecting to @Muse. If anybody from Meta sees this, I would love to get in touch privately and fix it 😊
   > @sarthakgh: “Still, it feels to me as if we could be only a year away from devices like this handling the majority of smartphone tasks for a meaningful number of people, with real competition for the iPhone arriv
   Also: The Neuron, Engadget

25. Meta says its Muse Charm AI gadget costs $299 and users can order it now by asking their Muse AI agent; the device comes with 12 months of free Verizon 5G
   Jay Peters / The Verge — https://www.theverge.com/tech/1037317/meta-muse-charm-ai-agent-gadget-price-release-date
   > @boztank: Ask your Muse to buy you (itself?) a Muse Charm!
   > @tooaverage: @weswinder my 87 year old nana told me yesterday she talks to meta ai😵‍💫 she asks random questions, her last q was asking who was a politician she didn't know
   > @oskarkaszubski: @finkd ... as a early buyer failed Humane AI pin I am beyond ecstatic. You guys are doing such a fantastic job with AI agents.
   > @cesarberardini: @Meta's Muse Charm: Zuckerberg, with you, everywhere, all the time. $299.
   > @kimmonismus: Meta muse charm looks like a very solid first step into the AI hardware segment, mainly focused on consumer market. However, since meta is now the first mover, I'm pretty surprised we haven't heared a
   Also: Financial Express, Mobile World Live

26. Cerebras' stock closes up 17.29% on Tuesday after the AI chipmaker announced a multiyear deal with Nvidia to speed up agentic work within AI systems
   Caleigh Keating / CNBC — https://www.cnbc.com/2026/12/01/cerebras-stock-nvidia-partnership.html
   Cerebras Systems stock soared 17.29% on Tuesday after the artificial intelligence chipmaker announced a multiyear partnership with competitor Nvidia.
   Also: Nvidia Newsroom

27. The UK Supreme Court overturns a ruling requiring Apple to pay Texas-based Optis a $502M lump sum for a 4G patent license spanning 2013 to 2027
   Sam Tobin / Reuters — https://www.reuters.com/business/retail-consumer/apple-wins-appeal-against-502-million-lump-sum-uk-patent-dispute-with-optis-2026-12-02/
   Apple on Wednesday overturned an order that it must pay US patent owner Optis $502 million plus interest for a patent licence …
   Also: 9to5Mac, AppleInsider, Bloomberg, Seeking Alpha, Channel NewsAsia, RuntimeWire

28. The US House passes BAAJA, a permitting overhaul that would speed up energy projects and make data centers pay more for grid power; Trump said he would sign it
   New York Times — https://www.nytimes.com/2026/12/01/climate/house-pass-baaja-permitting-energy.html?unlocked_article_code=1.UlE.wgEp.NIcrKizcET9-&smid=url-share
   The far-reaching bill, the biggest rewrite of environmental laws in a generation, was the target of intense lobbying.
   > @stephenm: THE BIGGEST DOMESTIC POLICY VICTORY IN GENERATIONS. Permitting reform is the single most important action to ensure America's unquestioned dominance as the global energy superpower.
   > @sayssimonson: Genuinely thrilled about BAAJA and so thankful for all the hardworking White House staff and Republican lawmakers and their staff who got this bill voted through. A wonderful display of thoughtful con
   > @reprileymoore: The days of Washington putting up barriers to American energy dominance are over! I proudly voted for BAAJA, the permitting reform bill we passed today, which is a major victory for American energy do
   > @apienergy: Permitting reform has bipartisan support. Now Congress needs to deliver. Pass BAAJA to help create jobs, lower energy costs and get America building again.
   > @mattyglesias: The norm of party discipline on rule votes are fun congressional arcana but the much larger majority that voted yes on final passage is more like the actual level of support for BAAJA (though even so 
   Also: CNBC, Bloomberg, The Verge, Semafor, Breitbart, Investor's Business Daily, Latitude Media, Forbes, +5 more

29. Stripe: AI agent orders via Link totaled just ~$20M from Black Friday to Cyber Monday; Shopify says orders involving AI-assisted product discovery rose 560% YoY
   New York Times — https://www.nytimes.com/2026/12/01/technology/ai-agents-black-friday.html?unlocked_article_code=1.UlE.lCxz.NOVlqnlA8gr5&smid=url-share
   A.I. agents bought about $20 million of items for their human owners over the busiest shopping week of the year, according to new data.
   > @eric_seufert: I'll publish a more thorough analysis tomorrow, but: Stripe's Agentic Commerce data for Black Friday is quite grim. Agentic spending through Stripe's Link (which includes travel and other non-retail c
   > @stevesi: 1998 and internet commerce
   > @eric_seufert: Black Friday and the agentic commerce attribution problem https://mdm.co/...
   > @emmacui: @benthompson argues the purchase isn't the point of agentic commerce, and that building the cart is. I agree, and it exposes a problem the payment rails don't solve yet: the cart is where the agent de
   > @vixsheikh: In this piece, @benthompson makes the point that we should evaluate “agentic commerce” more holistically - and focus more on the power of nurturing intent and unlocking discovery with agents, as oppos
   Also: Forbes, The Decoder, MDM, Memeburn

30. Sources: Trump disbanded a Biden-era DOJ and Commerce Department strike force that charged 25 tech national security cases, as AI labs face espionage threats
   New York Times — https://www.nytimes.com/2026/12/02/business/silicon-valley-spying-ai-nvidia.html

31. The Clay Mathematics Institute, which promised $1M to anyone who solved the Riemann hypothesis, says it is debating whether to award it to Anthropic's Alpöge
   Joe Tidy / BBC — https://www.bbc.com/news/articles/c6wy0pe2g1jdo

32. Sources: LA-based Chaos Industries, which makes autonomous drones to intercept other unmanned aircraft, is raising $750M at an $8.25B post-money valuation
   The Information — https://www.theinformation.com/articles/drone-startup-chaos-industries-talks-8-25-billion-valuation
   > @leomschwartz: Scoop: The drone defense startup Chaos Industries is in talks to raise at an $8.25 billion valuation led by Valor with significant investment from 8VC. Despite the Democratic victory in November, defe

33. Documents detail how malfunctioning Waymos strain city resources in Austin, Phoenix, and San Francisco, with police and other city officials bearing the burden
   Rebecca Heilweil / Fast Company — https://www.fastcompany.com/91632385/waymo-headaches-new-documents-glitches-san-francisco-austin-phoenix-onion-city-alphabet
   > @exzacklyright: @FastCompany got hundreds of pages of city records on Waymo. During last December's SF blackout there were nearly 1,600 stoppages of 2+ minutes, and about 60 cars had to be removed by humans. An ambul
   Also: Waymo

34. Canadian Foreign Affairs Minister Anita Anand says hackers stole 125K+ files from a military export permit system, as part of a suspected AI-enabled breach
   Christopher Nardi / National Post — https://nationalpost.com/news/canadian-politics/hackers-stole-at-least-125000-files-from-sensitive-government-military-export-system/
   Also: iPhone in Canada, Reuters, Al Jazeera, The Cyber Express, Canadian Press, CTV News, Engadget

35. MongoDB reports Q3 revenue up 24% YoY to $781.7M, above $762M est., slowing from 30% growth in Q2, and raises its FY 2027 guidance; MDB drops 9%+
   Janet H. Cho / Barron's Online — https://www.barrons.com/articles/mongodb-earnings-stock-price-f0514c21
   Also: Seeking Alpha, Investing.com, MongoDB, Inc., SiliconANGLE, Investor's Business Daily

36. Marvell reports Q3 revenue up 52% YoY to $3.16B, in line with estimates, and forecasts Q4 revenue above the average estimate but below the highest
   Dina Bass / Bloomberg — https://www.bloomberg.com/news/articles/2026-12-01/marvell-gives-sales-forecast-that-fails-to-hit-high-expectations
   > @rogoswami: Marvell thinks it can close Lumentum by the end of next year. Seems ambitious. $LITE $MRVL
   Also: 24/7 Wall St., Marvell Technology, Inc., Seeking Alpha, Reuters

37. Sources: Nvidia VP of Healthcare Kimberly Powell, who reportedly had an affair with Jensen Huang, is on leave and hasn't been active on Slack in recent weeks
   Bloomberg — https://www.bloomberg.com/news/articles/2026-12-01/nvidia-vp-who-is-said-to-have-had-affair-with-huang-is-on-leave?accessToken=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzb3VyY2UiOiJTdWJzY3JpYmVyR2lmdGVkQXJ0aWNsZSIsImlhdCI6MTc5NjE2MTQ1MSwiZXhwIjoxNzk2NzY2MjUxLCJhcnRpY2xlSWQiOiJUUERPU0pUOTZPU1AwMCIsImJjb25uZWN0SWQiOiJEQ0FGMjNFM0YyMkE0Qzk5OTM0RUMyRDEwNkM0ODc0NyJ9._X2NOUsjMV1bIsArgvdPRjKc6YST0IpPiBQfe64y9Ao
   > @brodyford_: scoop: Nvidia VP Kimberly Powell is on leave after news of an affair with Jensen Huang. She hasn't been seen in the office since. w/ @ianmking, @EdLudlow https://www.bloomberg.com/...
   Also: Fortune, Wall Street Journal, The Daily Beast, TMZ.com, Korea JoongAng Daily

38. Okta reports Q3 revenue up 12% YoY to $834M, above $816M est., and net income up 181% to $121M, but issues underwhelming guidance; OKTA falls 9%+
   Samantha Subin / CNBC — https://www.cnbc.com/2026/12/01/okta-okta-earnings-q3-2027-.html
   Also: Bloomberg, Okta Inc., Investing.com

39. Kernel, which builds cloud browser infrastructure to let AI agents navigate websites, maintain logins, and more, raised a $60M Series B at a $600M valuation
   J.D. Capelouto / Semafor — https://www.semafor.com/article/11/30/2026/ai-browser-startup-kernel-raises-60m
   Also: The SaaS News, PYMNTS.com, Tech Funding News

40. TerraFirma, which retrofits construction machines to make them semi-autonomous, raised a $290M Series B at a $2.9B valuation, months after a $100M Series A
   Anna Tong / Forbes — https://www.forbes.com/sites/annatong/2026/12/01/this-startup-turning-gamers-into-bulldozer-operators-raised-290-million/
   > @curious_graham: Not every day you get to be with the founders on announcement day. Today, @TerraFirma announces its $290M Series B at a $2.9B valuation, led by @felicis. After my first visit, part of me wanted to dro
   > @noah_schochet: Today, TerraFirma is announcing a $290M Series B at a $2.9B valuation, led by @felicis. This is not a science experiment. Robotic construction is already working at scale: - 80+ robotic machines deplo
   Also: FinSMEs, Felicis

41. GPT-6 Astra and GPT-6.2 Astra autonomously solved AISI's “Zero Energy” cyber range, a hardened network simulation with no deliberately planted attack paths
   AI Security Institute — https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date
   > @dantomlinsonmp: Important update from AISI. Very glad we provided a £120m funding boost for the institute at the Budget. On cyber and much else besides they are doing world-leading work, and we are backing them to st
   > @gdb: Astra for hard cyber tasks:
   > @jjamesaung: GPT-6.2 Astra is scary smart. In our hardest cyber task that took GPT-6 Astra $429 worth of tokens to solve, it was able to solve it much faster at $168. You can see how it uses generalised R&D skills
   > @theobearman: “AISI has built a series of harder ranges, in consultation with the National Cyber Security Centre (NCSC). Two models have now solved Zero Energy, AISI's hardest cyber range to date. Unlike The Last O
   > @aleksandrbowkis: AISI's hardest cyber eval falls to GPT 6 and 6.2 Astra. Both models autonomously conducted original security research. The speed of AI progress has been faster than many expected. It seems likely we w
   Also: National Cyber Security Centre, Türkiye Today, SecurityWeek, Infosecurity, Hindustan Times, Al Jazeera

42. Mercedes-Benz partners with Meta to integrate smart glasses with vehicle infotainment systems, starting with routing audio for drivers wearing Meta AI glasses
   Andrew Liszewski / The Verge — https://www.theverge.com/tech/1048085/meta-mercedes-benz-partnership-ai-glasses-audio-integration
   > @niccruzpatane: Meta and Mercedes-Benz just announced a collaboration that lets drivers send selected audio (navigation prompts, texts/messages, Mercedes Virtual Assistant interactions, and private phone calls) to th
   > @spenbaker: AI glasses going mainstream is good for $envx
   > @tape_vector: REMEMBER WHEN TALKING TO YOURSELF IN THE CAR MADE YOU LOOK CRAZY? NOW IT'S A PREMIUM AI FEATURE! 🤣...🧠 Google $GOOGL: Conversational intelligence and navigation. 🚘 NVIDIA $NVDA: Automated driving tech
   > @stocksavvyshay: Mercedes is partnering with $META to bring AI glasses into the driving experience giving Meta a way into the car without owning the phone or infotainment system. Mercedes already uses $GOOGL AI assist
   Also: Mercedes-Benz USA, Motoring Research, BusinessDay, Business Insider, Mercedes-Benz Group, Digital Trends, Fleet World

43. Google DeepMind releases CellGemma, an open foundation model for predicting cellular responses to therapeutic candidates, built on the Gemma 4 E4B architecture
   Sabrina Ortiz / The Deep View — https://www.thedeepview.com/articles/new-google-open-model-speeds-cancer-research
   > @sundarpichai: Exciting milestone for AI in biology! Our new open foundation model CellGemma predicts how human cells react to medicines to help accelerate cancer research. Working with our academic partners, we ran
   > @alexolegimas: The holy grail of AI for biology is a full model of the cell. Today we are one step closer to it. Excited for scientists to use this open CellGemma model in their research. [embedded post]
   > @rseroter: Great day for open models! Congrats to Amazon on an impressive-looking Ergo model. https://www.aboutamazon.com/ ... And I'm happy to see @GoogleDeepMind helping science with the new CellGemma https://
   > @saboo_shubham_: This is HUGE. f*** Cancer. CellGemma is a new OPEN model that predicts how human cells react to medicines. Build on our favourite Gemma 4. [embedded post]
   > @drrishabhonco: AI just helped CAR-T cells kill resistant solid tumor cells in the lab. 1 million simulations. Real biological results. The next revolution in oncology may come from GPUs, not just test tubes. Still p
   Also: ZDNET, Google, TestingCatalog AI News, Moneycontrol, The American Bazaar, AIM

44. Amazon plans to sell $13B in convertible notes due in January 2030, its first such financing since the dot-com era, after selling ~$97B in regular bonds in 2026
   Todd Bishop / GeekWire — https://www.geekwire.com/2026/amazon-is-borrowing-like-its-1999-new-13b-convertible-bond-sale-comes-as-ai-spending-outruns-cash/
   Also: Reuters, Amazon

45. Google updates Antigravity's ToS after a developer's Google account ban went viral, saying Antigravity violations won't trigger broader Google account bans
   Ben Schoon / 9to5Google — https://9to5google.com/2026/11/30/google-antigravity-terms-account-bans/
   > @sundarpichai: Thank you for raising this. Confirming it was automated account security signals, not Antigravity usage, that caused this temporary account lockdown. Glad it's resolved. But we are already looking at 
   > @_mohansolo: Resetting Gemini quota on AGY for all users 🚀 Some of the models like Gemini 3.8 Flash and Argon are leaving AGY. This allows us to simplify the options we provide in the model selector and consolidat
   > @_mohansolo: Hey all, we heard your feedback that our previous Antigravity Terms of Service caused some confusion, so we've updated them to be more clear about what's acceptable use, including allowing developers 
   > @itsnoahd: Update on this: This account has since been unbanned and I am back in action. I did not expect so many people to see this. And as such context is required. Over the past few weeks I've been in contact
   > @sundarpichai: Thanks to the AGY team for getting this quick/important step clarified for AGY devs. Met with the team today to prioritize more improvements across account security, processes and support - lot more i
