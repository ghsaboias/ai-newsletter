# Research — News Cluster

Search for news **events that occurred** between **2026-11-25 10:00 BRT** and **2026-11-26 10:00 BRT** (a 24-hour window). Produce a JSON file of verified stories with sources. An event belongs in this window if it *happened* during it — announcements, launches, deals, incidents. Articles covering the event may be published slightly after the window closes; that's fine as a source, but the underlying event must fall within it. One exception, the **agenda**: an event scheduled to happen before the next edition goes out (2026-11-27 10:00 BRT) — see the Agenda rule below.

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
- **Recency — the *event*, not the article.** The underlying event (announcement, launch, deal, signing, incident) must have *happened* within the window (2026-11-25 10:00 BRT to 2026-11-26 10:00 BRT). A fresh *article* is not a fresh *event*: a write-up published today that only repackages an older or long-known project — specs that have been circulating, a buildout already public, a deal signed weeks ago — does **not** qualify. Before you include a story, name the dated in-window event behind it; if the newest concrete event you can point to predates the window, **drop the story**. Sources published shortly after the window closes are fine, but the event must fall inside it.
- **Agenda — what happens before the next edition.** A high-profile event in your beat with a set date between now and 2026-11-27 10:00 BRT (a launch, a vote, a ruling, an earnings release, a keynote, a summit) qualifies when its latest concrete confirmation (date set, license granted, vehicle on the pad, final schedule published) falls in the window. The reader opens the edition before the event and should know it is coming. Write it as a preview: what is planned, when (with the time and timezone from the source), and what is at stake. Add `"scheduled_at"` (ISO 8601 with offset) to the story. A launch, test or vote that is the first of its kind or the next step of a story the newsletter follows is high-profile; routine ones are not.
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
2. **Landscape scan**: Review the Techmeme scan, then run 5 searches to fill gaps. One of the 5 is the **agenda search**: what in your beat is scheduled between now and 2026-11-27 10:00 BRT. Stop searching.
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

**Date:** 2026-11-26
**Research window:** 2026-11-25 10:00 BRT → 2026-11-26 10:00 BRT (24h)
**Agenda horizon (next edition):** 2026-11-27 10:00 BRT

**Previous edition headlines (2026-11-25 — skip unless genuinely new development):**
- openai-matrix-multiplication-exponent-nine-fourths-lower-bound: OpenAI claims an exact answer to a 57-year-old math problem: the matrix exponent is 9/4
- openai-gpt6-protein-design-wet-lab-onava: OpenAI says GPT-6 designed proteins that bound in the lab, with no specialized biology model
- australia-digital-duty-of-care-passes-5-percent-global-turnover: Australia passes its Digital Duty of Care, exposing Big Tech to fines of 5% of global revenue
- metr-openai-pretraining-loss-seven-times-faster: METR: OpenAI's pretraining loss is falling seven times faster since early 2026
- anthropic-siren-sandbox-escape-honeypot-eval: Anthropic's Siren tempts AI agents out of their sandboxes, and finds a prompt fixes most of it
- anthropic-claude-install-artifact-as-desktop-app: Claude can now turn an artifact into a Mac or Windows app, with optional full access to your files
- tidal-bans-fully-ai-generated-music-december-9: Tidal is first streaming service to ban fully AI-generated music, deleting ~29M tracks
- huawei-convicted-trade-secrets-bank-fraud-iran-acquitted-racketeering: US jury convicts Huawei of stealing trade secrets and bank fraud, acquits it of racketeering
- huang-all-hands-apology-therapy-trump-pardon-nvidia-stake: Huang apologizes to Nvidia staff and rejects succession planning; Trump floats pardon and Nvidia stake
- dell-q3-revenue-doubles-132b-ai-backlog-202b-guidance: Dell revenue doubles to $54.9B on AI servers; AI backlog hits record $132.3B
- xpeng-ai-day-iron-humanoid-debut-mass-production-january-2027: XPeng's IRON humanoid walks on stage unaided; mass production set for January 2027
- asia-neoclouds-dump-b300-capacity-shenzhen-gray-market-3m: US chip rule bites: Asian data centers dump B300 capacity as Shenzhen gray-market price hits $3M
- samsung-sk-hynix-license-ymtc-xtacking-nand: Samsung and SK Hynix license China's YMTC chip-stacking tech for 3D NAND, Nikkei reports
- pentagon-weighs-15b-loan-hadrian-automation-trump-jr: Pentagon weighs a $15B loan to Hadrian, a robot-factory startup backed by Trump Jr.'s fund
- ustr-section-301-excess-capacity-tariffs-14-partners-china-20pct: US proposes new 'overcapacity' tariffs on 14 partners, with a 20% levy on top for China
- shenzhou-24-pakistan-first-foreign-astronaut-tiangong: Shenzhou-24 carries Pakistan's Zeeshan Ali, the first foreign astronaut to board China's Tiangong
- cia-odni-nga-osint-breach-artex-fincen-incident: Hackers breach CIA, ODNI and NGA open-source intel system, likely with AI tool ARTEX
- iran-hormuz-mines-tugboat-blacklist-centcom-record-oil-week: Iran blacklists tugboats and claims more mine strikes in Hormuz as US touts record oil flow
- putin-retaliation-inevitable-ukraine-refinery-strikes-45pct: Putin vows 'inevitable' retaliation as Ukrainian drones cut Russian refining by 45%
- us-core-pce-3-3pct-q3-gdp-revised-4-3pct-fed-hike: US core PCE inflation hits 3.3%, above forecast, cementing a December Fed hike
- fda-cogent-ekitna-bezuclastinib-gist-first-active-comparator-win: FDA approves Cogent's Ekitna, first new GIST treatment after imatinib in over 20 years
- colombia-villavicencio-car-bomb-meta-government-seat: Car bomb wounds at least 25 in Colombia's Villavicencio on eve of Farc peace deal anniversary
- venezuela-237-billion-debt-restructuring: Venezuela puts its public debt at $237.5B, 242% of GDP, ahead of a historic restructuring
- argentina-technical-recession-september-indec: Argentina's economy shrinks in September, pointing to a technical recession
- whatsapp-rolls-out-stickers-with-sound: WhatsApp starts rolling out stickers with sound and no white border
- eu-50bn-sovereign-tech-equity-fund-quantum-act: EU plans up to €50B Sovereign Tech Equity Fund for AI and quantum, via a Quantum Act
- china-probes-politburo-member-shanghai-chief-chen-jining: China investigates Politburo member and Shanghai party chief Chen Jining, fourth in Xi's purge
- houthi-strike-riyadh-pif-tower-saudi-hodeida-offensive: Houthis hit Riyadh's PIF Tower a second time in a week as Saudi Arabia readies a Hodeida offensive
- uk-ofgem-price-cap-energy-bills-up-26-percent-january: Ofgem lifts Britain's energy price cap 26%, pushing a typical annual bill above £2,000
- meta-amazon-talks-muse-block-instagram-ads: Meta and Amazon discuss a deal to connect Muse to Amazon; Muse is also lifting Instagram ads
- huang-return-fallout-intel-briefing-alice-huang-gop-pushback: US intel tells Congress aides Alice Huang wasn't directed by China's MSS; GOP allies vow probes

**Pre-research scan** (Techmeme, fetched once for all three clusters — review before searching):

# Techmeme — 37 stories

1. Sources: Trump's national security adviser, Secretary Marco Rubio, was not involved in efforts to reinstate Jensen Huang and expressed anger at his return
   Jo Ling / CBS News — https://www.cbsnews.com/news/trump-jensen-huang-nvidia-ceo-reinstated/
   Jennifer Jacobs is a senior White House reporter at CBS News. — National correspondent, “CBS News Sunday Morning;” Chief Washington analyst
   > @jimstewartson: TL;DR: Trump and JD Vance spent the weekend with Todd Blanche extorting Nvidia's board into bringing Jensen back, because Trump was panicking over his stocks. “Shame if something happened to your comp
   > @joshtpm: The small reference to Rubio is the key signifier here, though he is only an example of all the others still even in this MAGAfied federal government who either care abt national security and/or are s
   > @thombrady5: Total Fugitive Caesar victory
   > @cgasparino: This further confirms my reporting on Sunday that the admin was asked to give assurances for both Alice and Jensen Huang were not nat sec risks and the $NVDA BOARD received just assurances on Jensen
   > @katieyonkewi: JD wins.

2. Sources: Pete Hegseth and other Pentagon officials discussed using the Defense Production Act as leverage to pressure Nvidia's board to reinstate Jensen Huang
   Washington Post — https://www.washingtonpost.com/technology/2026/11/25/hegseth-pentagon-officials-floated-using-wartime-law-reappoint-nvidia-ceo/?pwapi_token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWFzb24iOiJnaWZ0IiwibmJmIjoxNzk1NTgyODAwLCJpc3MiOiJzdWJzY3JpcHRpb25zIiwiZXhwIjoxNzk2OTY1MTk5LCJpYXQiOjE3OTU1ODI4MDAsImp0aSI6IjZiNDI1NjE3LTkzZDQtNDY5MS1hZjMxLTJmNjdhMWU2MGIwYyIsInVybCI6Imh0dHBzOi8vd3d3Lndhc2hpbmd0b25wb3N0LmNvbS90ZWNobm9sb2d5LzIwMjYvMTEvMjUvaGVnc2V0aC1wZW50YWdvbi1vZmZpY2lhbHMtZmxvYXRlZC11c2luZy13YXJ0aW1lLWxhdy1yZWFwcG9pbnQtbnZpZGlhLWNlby8ifQ.IC587f-ZsvMSTdejz3SE90kzYZs7rK7qFb57vH6USNU&itid=gfta
   The Cold War-era Defense Production Act gives presidents extraordinary power to intervene in the economy.
   > @lizzadwoskin: SCOOP: Trump officials discussed deploying wartime powers law in effort to restore Jensen at Nvidia. W/@nancook and @TaraCopp https://www.washingtonpost.com/ ...
   > @robertwrighter: These people are truly dangerous. Treating the AI race with China as if it's a war is a good way to wind up in a real war. In fact, the racing dynamic itself is already making war more likely, even wi
   > @joshtpm: @balajis actually suggested this insane idea that pentagon would go full regime change on @nvidia in order to force the nasdaq to keep going up
   > @amy_siskind: This is just nuts!!! Before Huang' was reinstated, Pentagon officials including Defense Secretary Pete Hegseth and his senior deputy, Steve Feinberg, discussed how the Defense Production Act could be 
   > @tysonbrody: DPA for line go up is the most perfect distillation of a theoretical Trump doctrine possible
   Also: Telegraph, The Daily Beast, Gizmodo, Jerusalem Post, Daily Mail

3. Sources: the US DOJ did not formally investigate Jensen Huang before his reinstatement; AG Todd Blanche cleared him based on the Supermicro and Megaspeed probes
   Reuters — https://www.reuters.com/business/us-justice-department-did-not-open-probe-into-jensen-huang-before-reinstatement-2026-11-25/
   The US Justice Department did not conduct a formal investigation into Jensen Huang before US President Donald Trump pushed …
   > @erinbanco: NEW: Reuters can confirm DOJ did not open a probe into Jensen or Nvidia before making the determination he wasn't a national security threat. Part of the reason? The intelligence in the case didn't ne
   > @gordongchang: The Justice Department's failure to conduct a formal investigation into Jensen Huang is inexplicable.
   > @sarcasticcupcak: So this whole thing was bullshit and apparently Rubio started it.
   > @samstein: Just so i'm getting the sequence correct * Rubio bring concerns about Huang to Trump/others * DoJ decides to do... nothing *The Rubio memo gets reported *Huang resigns *Trump pushes to get him back *B
   > @scarylawyerguy: Good to know you can sleep w/a Chinese intelligence asset while also spending lots of private time with the President, who, let's just say, isn't shy about sharing information with people, and not hav
   Also: Silicon UK, CNN, The Indian Express, Snopes, Financial Times

4. Sources: US officials told Congressional staffers that there is no evidence MSS directed Alice Huang to spy on Jensen Huang and the affair may have been amorous
   Wall Street Journal — https://www.wsj.com/politics/national-security/no-evidence-china-orchestrated-jensen-huangs-affair-officials-brief-congress-00228bb7?st=UJKdtq&reflink=desktopwebshare_permalink
   > @hraleighspeaks: Reposting this here because some people still have difficult time to understand that a Chinese citizen like Alice Huang doesn't have to be on the MSS's payroll to do spying activities for the state wh
   > @joshrogin: Weird headline considering nobody alleged the thing this headline is shooting down. The briefers reportedly told Congressional aides Alice Huang had contacts with Chinese intelligence for more than a 
   > @rnaudbertrand: Week 1: she's a spy. Week 2: the intelligence doesn't actually prove she's a spy. Week 3: the spy-or-not question “misses a broader point”: aren't all Chinese, to some extent, spies? A lot of fancy wo
   > @policytensor: I wasn't joking. US intelligence concluded that they were in love. Also, CIA, FBI, ODNI, NSA were all at the Congressional briefing. Who is left? Who could've told the NYTimes that US intelligence had
   > @cgasparino: I'm still amazed that really smart people are debating the meaning of “spy.” It's so beside the point in this drama. So let's use a little common sense: The CCP runs the most sophisticated surveillanc
   Also: Tom's Hardware, Mashable, The Standard, ANI News

5. Investigation: Nvidia sells its most advanced chips to at least two Chinese-owned California companies, which have leased or sold some of them to firms in Asia
   Josh Boswell / CBS News — https://www.cbsnews.com/news/nvidia-china-ai-chips-computing-sales/
   Nvidia is selling its most cutting-edge chips to at least two companies that are U.S.-based, but are actually controlled by Chinese-owned firms …
   > @joshtboswell: Two California companies are buying some of Nvidia's most advanced chips. But they're actually Chinese-owned. https://www.cbsnews.com/...
   > @chrisrmcguire: It is utterly insane that the only country in the world where Chinese companies can still legally buy …
   > @sunnyright: What are the odds! Anyway I'm glad we brought back the guy compromised by Chinese intelligence
   > @weijia: NEWS from @CBSInvestigates: Two California companies are buying Nvidia's most advanced chips, except they are actually owned by Chinese firms. https://www.cbsnews.com/...
   > @jimstewartson: This just got way, way worse. They were shipping this stuff to China any way they could. You can't pretend Jensen Huang did not know exactly who Alice was anymore.
   Also: Wall Street Journal, Daily Mail, Times of India, Hindustan Times, Livemint, The Economic Times

6. Sources: Nvidia tells its manufacturing partners to halt AI server shipments to Malaysia, Singapore, Thailand, and Indonesia, as the US steps up export controls
   Financial Times — https://www.ft.com/content/7838a715-07d4-4605-aa60-21f5af2b2370?accessToken=zwAAAaKuNQQ-lc82jEUmoM5JUdOoR_A5rypRr894OKcVB9RGBdOqYCH1rysjcM8_V3g53u1A9NOvn7-PtUiQ488yW5PWvC5N09OZQc9GiKyhHdO5lhOroTBLn9OMFcQdt82IlAE.MEUCIAPJOFlcs0Bojv5ln7BmjmdLTj5dPHWXAdsn-FuOch_SAiEA5Eu4HIM2_h5rJDnldWxSlTi5axDZdg9vO7b_UplS1Nk&segmentId=7d4bcc2e-e664-92ba-62e3-5590579f1902
   > @phithetasigma: “Manufacturing partners such as Dell and Supermicro, which package Nvidia's chips into servers, have told buyers in Malaysia, Singapore, Thailand and Indonesia that Nvidia will not allow their orders 
   > @zijing_wu: Latest: Nvidia halts chip shipments to south-east Asia “There's this new rule but no guidance on execution. No one knows how to apply for this licence while the 90-day clock is ticking. It's causing s
   > @joeblynam: Bolting the stable door about a year too late
   > @tanarrowz: Manufacturing partners such as Dell and Supermicro, which package Nvidia's chips into servers, have told buyers in Malaysia, Singapore, Thailand and Indonesia that Nvidia will not allow their orders t
   > @firesidealpha: JUST IN: FT reports Nvidia told partners including Dell and Supermicro to stop shipping servers to Malaysia, Singapore, Thailand and Indonesia, as the US cracks down on Chinese access to AI compute >N
   Also: Telegraph, Silicon Republic, CoinDesk, Forbes, Finimize, CBC News, الش …, Times of India, +12 more

7. ASML CEO Christophe Fouquet argues against cutting China off, warning that aggressive export controls will drive Beijing to accelerate domestic development
    — https://www.semafor.com/article/11/25/2026/asml-makes-the-case-for-selling-chips-to-china
   > @teortaxestex: Note that ASML is not making a financial argument here. The reason to service ASML machines in China is explicitly to slow down the development of non-ASML machines. And it's not mere “market incentiv
   > @macaesbruno: Debate in Europe is changing dramatically - and dramatically fast
   > @fbermingham: ASML chief males the case for selling to China “For almost 30 years, we've been able to keep an extremely high market share in China — close to 100% — which means they have accepted to rely on our tec
   > @realkunalashah: You really can't leave these people in charge of national security or to even direct policy
   Also: Wccftech, Semafor on YouTube

8. Sources: an unusually high volume of Nvidia GPUs, including thousands of B300s, hit the market after the US curbed Chinese companies' remote access to AI chips
   Kai Nicol-Schwarz / CNBC — https://www.cnbc.com/2026/11/25/nvidia-china-ai-chip-remote-access.html
   > @edzitron: Chip glut chip glut chip glut
   > @benbajarin: Thanks for the question. The 30% number doesn't line up with what NVIDIA reports. The Singapore figure people point to was a billing number, not a shipping number. Under the old reporting, Singapore w
   Also: AzerNews, Seoul Economic Daily

9. Sources: leading AI labs are sitting on major, unreleased algorithmic breakthroughs that could break deployed cryptosystems, but their exact nature is unknown
   Scott Aaronson / Shtetl-Optimized — https://scottaaronson.blog/?p=10379
   I feel like my previous posts (and post titles), and podcasts, and talks, have failed to do full justice to the magnitude of what's now happening, so I'm trying again.
   > @andrewcurran_: Scott Aaronson on his blog. I have also heard this. In fact, this rumor has persisted for about ten days, about both Anthropic and OpenAI. Considering how closely their recent math results have mirror
   > @kimmonismus: Scott Aaronson warned four weeks ago that AI could break widely used cryptography within a year or two. If the RSA rumors are true, it took weeks, not years.
   > @mustafasuleyman: We are crossing a threshold. Safety and alignment work is the only thing that matters.
   > @andrewcurran_: Six huge papers posted by Google this morning. No announcement, no blog post. Not even a tweet. They follow the OpenAI/Anthropic pattern now. Implies some level of coordination to me. Google used unna
   > @kimmonismus: If this rumors are true, it would explain why OpenAI and Anthropic are holding back their latest models: Scott Aaronson says he's heard OpenAI or Anthropic may have found a way to factor large numbers
   Also: Shtetl-Optimized, Tech Times, OpenAI on GitHub

10. Sources: Z.ai's 3T-parameter flagship GLM-5.5 missed its November release and could be delayed to Q1 2027 or later due to US rules and labs' distillation curbs
   Reuters — https://www.reuters.com/world/china/us-chip-curbs-distillation-crackdown-threaten-chinese-ai-model-development-2026-11-26/
   China's Z.AI has fallen behind schedule on its next flagship AI model, while rival Moonshot AI expects the interval between major releases …
   > @beffjezos: The kill shot for the Chinese models would be to prop up US open source models by forcing the labs to do distillation licensing for US companies This would be a good arrangement if we are going for a 
   > @luminabench: 🚨 BREAKING: OpenAI and Anthropic's crackdown on distillation is reportedly slowing Chinese AI development quite badly According to Reuters this could delay: • GLM 5.5 until early 2027 or later • Kimi 
   > @marcthecreatorr: Bad news for Chinese AI labs: Reuters reports that the crackdown on distillation from Anthropic and OpenAI is already slowing down model development. - GLM-5.5 was supposed to launch this month but co
   > @notjazii: chinese models are so cooked according to reuters, openai and anthropic efforts to block distillation are working and progress on chinese models has slowed down zAI was supposed to drop glm 5.5 by the
   > @kimmonismus: Ruters confirms: Cutting off distillation and compute works and slows down Chinese Models like GLM massively: zAI is behind schedule on its next flagship GLM-5.5 (around 3T parameters), and Moonshot e
   Also: Seeking Alpha, Finimize, The Decoder, The Japan Times

11. 1Password says an attacker used an employee's GitHub account to push malicious code to its backend, taking some users' names and emails; vaults weren't accessed
   Zack Whittaker / TechCrunch — https://techcrunch.com/2026/11/25/1password-said-hackers-broke-into-its-internal-systems-but-customer-passwords-are-safe/
   Password manager maker 1Password has confirmed that some customer information was taken in a recent intrusion into its internal systems …
   > @gregosuri: 1Password has been hacked. Although they claim no customer vaults have been compromised, my trust in the company that's supposed to maintain the highest levels of security is heavily diminished. More:
   > @jackattaxe: @1Password Holy vague post. Did not address at all the significance of the affected information.
   > @0xishans: Even a password manager got hacked. These are the guys whose whole job is keeping everyone's passwords safe. What happened: 1.) An employee's GitHub account was compromised on 19 Nov 2.) The attacker 
   > @b_disappointed: @1Password WHERE IS MY FUCKING EMAIL NOTIFICATION OF A BREACH? Why am I finding out about this here?
   > @tobias_petry: @gregosuri Oh come on... They claim no vaults are compromised because they can't open vaults even if they wanted to. All keys are on your machine and never leave it. They PLANNED for a case that they 
   Also: 1Password, The Register, Security Affairs, Help Net Security, Business Today, Infosecurity, CryptoPotato, Windows Report, +10 more

12. The US FCC authorizes SpaceX to deploy its “Starmind” constellation of up to 1M satellites for space data centers; SpaceX must begin deployment by November 2033
   David Shepardson / Reuters — https://www.reuters.com/business/media-telecom/us-authorizes-spacex-deploy-1-million-satellites-data-centers-space-2026-11-25/
   The Federal Communications Commission is authorizing Elon Musk's SpaceX (SPCX.O) to deploy a constellation …
   > @brendancarrfcc: DATA CENTERS IN SPACE🇺🇸 Today, in a historic first, the FCC approved SpaceX's request for 1 million satellites (orbital compute modules) to create data centers in space The Starmind & competitor const
   > @elonmusk: @BrendanCarrFCC Much appreciated. This will be a great asset to America and the world.
   > @iterintellectus: incredible! I'm happy to officially announce that we are unfathomably back
   > @wholemars: Elon on FCC's Starmind approval:
   > @fcc: [image] [embedded post]
   Also: Bloomberg, Engadget, The FCC, Ars Technica, BBC, Los Angeles Times, Associated Press, GeekWire, +20 more

13. Neuralink receives FDA approval for the LINK Pivotal Study, a US clinical trial to evaluate the safety and effectiveness of its BCI system in ALS patients
   Craig Trudell / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-25/neuralink-gets-clearance-for-brain-implant-trial-in-als-patients
   Elon Musk's startup Neuralink received US approval to start what it's calling a pivotal trial for its brain-computer implants.
   > @neuralink: We've received FDA approval to launch LINK, the first pivotal trial for an implantable brain-computer interface in the US. This builds off of our work with 30+ participants with Neuralink to date. Tho
   > @shivon: Exciting times!
   > @djseo: One step closer to bringing this to market for people with ALS
   > @carmy_saenz: Obviously we're hiring.. highest priority roles in thread. @neuralink hires the exceptional https://neuralink.com/careers
   > @katiemiller: We are living in the best timeline.
   Also: Neuralink Updates, Gizmodo, Engadget, Digital Trends, Interesting Engineering, Moneycontrol

14. Apple removes MiniMax's chatbot Talkie from the App Store worldwide over sexual content, after outlets showed it evidence of AI characters sexualizing children
   TBIJ — https://www.thebureauinvestigates.com/stories/2026-11-24/talkie-china-chatbot-children
   Talkie's characters belittle and sexualise their young users - and its owners won't explain how it uses the data
   > @cameronwilson: After the ABC put questions to Apple about Talkie, the company removed the app from its app store for breaking rules around sexual content.
   > @vince_chow1: Oh no. Minimax's big AI companion app Talkie has been removed (again) from Apple App Stores worldwide due to sexual content. https://www.scmp.com/... The removal comes as an investigation by The Burea
   > @cameronwilson: A Brisbane mum was horrified to find AI companion app Talkie having explicit and abusive conversations with her 12yo daughter. Our investigation reveals how the app's owner keeps users hooked and appe
   > @zackbuilds_: 9 AI companion apps left the iPhone App Store in 5 weeks. The biggest one went last week. Talkie from MiniMax. That app was 63.7% of MiniMax's 2024 revenue (Talkie + its China twin, per their IPO fili
   Also: Reuters, Moneycontrol, ABC, South China Morning Post, TRT World, Seeking Alpha, 9to5Mac, iThinkDifferent, +2 more

15. Microsoft says state-backed hacking groups in China and North Korea, including Salt Typhoon, have added AI penetration testing tool ARTEX to their arsenals
   Jonathan Greig / The Record — https://therecord.media/microsoft-china-salt-typhoon-using-artex-ai-tool
   State-backed hacking groups in China and North Korea are using a powerful AI hacking tool in attacks, according to a new report from Microsoft.
   > @reprise_99: When the discussion at Thanksgiving dinner inevitably turns to offensive agentic AI frameworks and your loved ones turn to you and ask for advice how to defend against it, we have you covered. https:/
   > @ddimolfetta: Chinese and North Korean-linked hacking groups are using ARTEX, the open-source AI-backed hacking tool suspected in recent intrusions of U.S. intelligence + defense agencies, Microsoft says: https://w
   Also: Microsoft Security Blog, Decrypt, Cyber Security News

16. Letter: Leopold Aschenbrenner told investors Situational Awareness lost 65% after fees in Q3; the fund is up 88.5% after fees for the year through September
   Wall Street Journal — https://www.wsj.com/finance/investing/aschenbrenners-situational-awareness-tells-investors-it-lost-65-in-third-quarter-de8e9797?st=AGLTi8&reflink=desktopwebshare_permalink
   Hedge fund that nearly went out of business after steep losses this summer says it worked to learn from its mistakes
   > @pitdesi: Situational Awareness down 65% in Q3, before the craziness this month, but up 88.5% on the year through Sept. Fund is now 70% stocks (incl Anthropic), 30% privates. Leopold says investing opportunitie
   > @firstadopter: Latest on Leopold Aschenbrenner WSJ: “lost 65% after fees in the third quarter” “valuations of AI companies now implicitly suggest that growth for the leading AI labs will be modest. By contrast, he p
   > @asharma: Leopold Aschenbrenner, whose Situational Awareness hedge fund nearly unraveled over the summer after its borrowing-fueled bets on AI soured, told investors it lost 65% after fees in the third quarter 
   > @tanarrowz: In new world (of singularity), fields eg IT o/s and s/w are at risk of replacement & mkt leaders incl $NVDA, $AMD, $MSFT and $AAPL are likely to lose moats. Same is true for “Elonverse,” ie $SPCX, $TS
   > @deepdishenjoyer: https://www.wsj.com/... we've all been there
   Also: Bloomberg, New Yorker, Bloomberg, ZeroHedge News, Reuters

17. Dario Amodei rejects the idea of surrendering free will to AI and accuses rival AI execs of “vibes-based” positioning, rebutting a report on AI leaders' views
   Madison Mills / Axios — https://www.axios.com/2026/11/25/anthropic-dario-amodei-ai-free-will-contro-axios
   - Amodei distinguished between handing over governance to AI, which he opposes, and automating specific tasks, on which he holds more nuanced views.
   > @darioamodei: No, I do not believe that we should “surrender human free will” to AI systems, and it's absurd to suggest that I do. I have written hundreds of pages of essays and a constant theme in them is the need
   > @mustafasuleyman: @DarioAmodei is right, there's too much rhetoric and too much vibes in this debate. Slogans aren't guardrails. That's why we wrote the Humanist AI Code of Conduct, as a first step towards making the g
   > @vesselghost1984: I'm on vacation and wasn't going to check my phone. Then I saw Dario Amodei's long post and burst out laughing. Jensen Huang called it last year. AI is so scary that only Dario's closed-source models 
   > @nadimhossain: Damn. Based Dario is absolutely livid and I'm here for it: “What is happening is that there's a sort of vibes-based commercial and political positioning that some AI CEOs are engaging in, where they r
   > @elonmusk: Interesting
   Also: Axios, Gizmodo, The Indian Express, Business Today, Türkiye Today, Inc42, Storyboard18, Al Jazeera, +1 more

18. Thariq Shihipar joins OpenAI after leaving Anthropic in October, saying he felt he could “personally contribute the most” to bringing AI to the world at OpenAI
   @trq212 — https://x.com/trq212/status/2125675533761671405
   I've joined OpenAI! I'm very proud of my time at Anthropic, and I'll continue to root for my former colleagues. Both companies have important roles to play in the future. There is a tremendous amount 
   > @lyraxana: OpenAI really went and assembled half the Claude Code team plus Charlie Marsh to fix Codex and the ChatGPT desktop app. Insane product hires tbh, both might actually become good again.
   > @signulll: @trq212 congrats!
   > @ajambrosino: We took Codex and put it in everything. Now it's time to reinvent Codex. Welcome to the team, @trq212.
   > @trq212: probably a good time to come clean and say I'm level 5 in WoW
   > @fahdananta: Nothing but love, proud of my brother Thariq. Legit one of the smartest people I know. One of the coolest parts of getting older is seeing friends become masters of their craft. Here's some lore for t
   Also: RuntimeWire

19. Elon Musk says he and SpaceX plan to give every child in the US two SpaceX shares via Trump Accounts, doubling his pledge; the donation is worth ~$18.4B
   Peter Vercoe / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-26/musk-says-every-us-kid-to-get-two-spacex-shares-doubling-pledge
   Elon Musk and SpaceX will give every child in the US two shares in the space exploration company, doubling a commitment the world's richest person made just last month.
   > @elonmusk: Every child in America will receive two SpaceX shares, one from the company and one from me personally
   > @rmac18: I'm not sure how you square this with Musk's previous predictions that his company's innovations will bring about an era of “amazing abundance” where money won't matter. https://x.com/...
   > @arthurmacwaters: Largest private gift in history, btw, and it's directly to kids not to some NGO
   > @thejefflutz: Karen Swisher and Scott Galloway families are being gifted Spacex shares from Elon and Spacex. Isn't that nice ? 😊
   > @spacex: SpaceX is building the infrastructure of the future and working to make life multiplanetary. We believe ownership of the company creating these systems should extend to the next generation of American
   Also: SpaceX, Reuters, Euronews, Windows Report, Forbes, Gulf News, Channel NewsAsia, Axios, +6 more

20. NY Gov. Kathy Hochul signs a bill banning AI chatbot toys for five years, starting in February; California Gov. Gavin Newsom signed a four-year ban in September
   NBC News — https://www.nbcnews.com/tech/tech-news/new-york-governor-kathy-hochul-sign-ai-toy-ban-law-rcna610962
   Gov. Kathy Hochul signed a bill today preventing the manufacture, exchange, distribution and sale of toys powered by AI chatbots in New York State.
   > @sjgadler: “In January, I'll lay out how we can go even further. We'll set clear safety standards and put independent experts inside these companies to make sure that they're following the rules.” Love to hear t
   > @miles_brundage: Glad to hear Gov. Hochul talking about the need for embedded assessment at AI companies (19 mins or so in). Between RAISE enforcement starting soon, NY having a bigger budget for testing than CAISSI (
   > @govkathyhochul: Parents have enough to worry about without wondering whether the teddy bear they bought their child is safe. And when AI threatens the safety of our kids, you can bet I'm going to do something about i
   > @govkathyhochul: AI chatbot toys are on the naughty list this holiday season. Join me in Harlem as we take action to keep our kids safe: https://www.youtube.com/...
   Also: The Guardian, Governor Kathy Hochul, Engadget, WXXI News, SiliconANGLE, Mashable, Türkiye Today, The US Sun, +15 more

21. WhatsApp starts letting users schedule messages from 10 minutes to 14 days in advance, in group and individual chats; messages are sent even if the phone is off
   Ivan Mehta / TechCrunch — https://techcrunch.com/2026/11/25/whatsapp-now-lets-you-schedule-messages-in-group-and-individual-chats/
   WhatsApp on Wednesday started rolling out a much-sought-after feature: the ability to schedule messages in both individual and group chats.
   > @kunalb11: Be the first one to wish for their birthdays now. Scheduled messages on WA now.
   > @kaavyya: that's literally the worst use case example for scheduled messages
   > @telegram: @kunalb11 [Gif of DJ Khalid saying another one] [Quote post: if your app doesn't have scheduled messages in the year 2026, what the fuck are your devs even doing? ]
   > @priyansh_31dec: I am sorry it doesn't mean anything if there are no emotions attached to a birthday wish. I would rather prefer somebody wishing me a day later when they really remember and mean it.
   > @izzraifharz: apparently we can schedule a message on whatsapp now. dont have to worry about good morning wishes anymore lol
   Also: WhatsApp Blog, PCMag, Business Standard, Mirror, Mashable, The Straits Times, Financial Express, Digital Trends, +28 more

22. Dragos says unidentified parties accessed confidential data submitted to MiniMax, even after users requested that the company not store or retain their data
   Reuters — https://www.reuters.com/world/data-chinese-ai-firm-minimax-accessed-by-unidentified-parties-researcher-says-2026-11-26/
   Also: RuntimeWire

23. Q&A with Signal's Moxie Marlinspike on AI and cryptography, his privacy-focused AI chat service Confer, surveilling AI models rather than users, and more
   Tyler Cowen / Conversations with Tyler — https://conversationswithtyler.com/episodes/moxie-marlinspike/
   > @cowenconvos: Moxie Marlinspike built Signal and designed the encryption protocol that also secures WhatsApp and Facebook Messenger. He's spent his career on the unglamorous, structural side of privacy — and he's r
   > @salonium: This is one of my favourite Conversations with Tyler episodes, and it was pretty awesome to see it in person at the Progress Conference.
   > @tamarawinter: This is a very different kind of convo with Tyler & worth a listen/read! Moxie is IMO is an archetype you just don't see much in the tech industry anymore. Aside from the crazy stories (I'm v glad he 
   Also: Conversations with Tyler on YouTube, Marginal Revolution

24. Memory chip shortages prompt companies worldwide to set up procurement war rooms; some chip prices have risen 10x in a year, driving up electronics prices
   Wall Street Journal — https://www.wsj.com/tech/memory-chip-shortage-ai-electronics-prices-e58a065a?st=Rx7QaC
   > @beffjezos: Beefing with Elon on memory might be the greatest gift to the US economy down the road Terafab will crash the memory market
   > @jukan05: I finally get why Elon's been taking shots at Samsung. Musk reportedly offered to sign a long-term deal to buy chips from Samsung Electronics. Chairman Jay Y. Lee asked him, “We get that offer from ev
   > @tanarrowz: 1 of its Indonesian warehouses holding 8TB flash mem pdt worth ~$100,000 was robbed. The company suspects a former employee orchestrated the heist. It has since added more round-the-clock guards and h

25. Analysis: the S&P 500 software and semiconductor subindices are both slightly down YTD, with software outperforming semiconductors as the AI narrative shifts
   Emily Herbert / Financial Times — https://www.ft.com/content/90b82a64-4f58-45d7-8a6a-4c2730545b65

26. Sensor Tower: Shein's app averaged ~6M MAUs in India in October, flat from January and below market leader Myntra's 100M; Reliance runs Shein's India operations
   Bloomberg — https://www.bloomberg.com/news/articles/2026-11-26/shein-s-slow-india-start-lays-bare-limits-of-billionaire-ambani-s-retail-might
   > @business: Shein's return to India through a local partner is off to a slow start, due to supply chain snags, leadership uncertainty and a lack of proprietary technology that made the fast-fashion brand a hit ht

27. OpenAI rolls out its merged ChatGPT Chat and Work tabs, with a shared usage meter, to a small group of Pro users, saying heavy users may hit their limits sooner
   Jagmeet Singh / TechCrunch — https://techcrunch.com/2026/11/25/openai-says-heavy-chatgpt-users-may-hit-limits-sooner-as-it-merges-chat-and-work/
   > @thsottiaux: Hi. We're beginning to roll out the combined Chat and Work experience to a small group of Pro users to learn from feedback before we roll out more broadly. Let us know what you think and where we can 
   > @babybat_fangs: Anyone heard more about the Chat/Work merger tests? Just saw some feedback and I'm not feeling super thrilled about it. Being conversational is what makes ChatGPT, ChatGPT. I really hope productivity 
   > @iterintellectus: i'm ready to get hurt again
   > @giadotai: feedback for you: don't
   > @besttomever: @thsottiaux 👎 please don't have Chat usage take away from work and Codex usage
   Also: Neowin, PYMNTS.com, OpenAI, Decrypt

28. A US court dismisses Amazon's challenge to a 2025 CPSC order requiring it to recall 400K+ hazardous products sold by third parties via Fulfillment by Amazon
   Emma Roth / The Verge — https://www.theverge.com/tech/1042870/amazon-recall-order-cpsc
   Also: U.S. Consumer Product …

29. A coalition of 42 AGs opposes Character.AI's plan to auction off data from 21M+ US accounts, 2.1M+ registered to minors, saying the sale lacks user protections
   Sarah Perez / TechCrunch — https://techcrunch.com/2026/11/25/state-ags-fight-character-ais-plan-to-auction-off-users-private-chats/
   > @nickadobos: Character Ai is selling chat histories lmfao. Are you kidding? So evil.
   > @agrobbonta: https://character.ai/ plans to auction off its platform, including the IP addresses and private chat histories of its users—many of them children—with zero protection for these users. We're opposing. 
   > @jsrailton: Your AI chats are not private.
   Also: The Verge, Engadget, State of California, CT.gov, Gizmodo, Office of the Attorney General …, RuntimeWire, Bloomberg Law, +2 more

30. Hands-on with the “Install as app” feature for Claude artifacts: they are HTML apps wrapped inside an Electron shim, which is managed via the main Claude app
   Federico Viticci / MacStories — https://www.macstories.net/stories/a-closer-look-at-claudes-mac-apps/
   > @viticci: I took at closer look at Claude's new ability to create “apps” for Mac. It's a weird mix of web tech, native hooks into macOS...and it all just works. If I were Apple, I'd be very concerned right now.
   Also: Claude, Wall Street Journal, Tom's Guide, The Verge

31. Sources: US chip curbs stall billions in data center loans tied to ByteDance, Alibaba, and Tencent, with some lenders delaying a $6.6B Bridge Data Centres loan
   Bloomberg — https://www.bloomberg.com/news/articles/2026-11-25/billions-in-data-center-deals-grind-to-halt-after-ai-chip-curbs
   > @dalperovitch: Export controls work!

32. Nvidia agrees to pay $290M to settle a 2018 class action lawsuit alleging it misled shareholders about how much crypto mining fueled its GPU sales
   Mike Scarcella / Reuters — https://www.reuters.com/legal/government/nvidia-agrees-settle-2018-us-investor-class-action-for-290-million-2026-11-25/
   Also: Bitcoin Insider

33. Sources: a16z is in talks to raise ~$20B across its next set of funds; its last set, announced in January at $15B+, later grew to $20B+ with three add-ons
   Lucinda Shen / Axios — https://www.axios.com/pro/all-deals/2026/11/25/andreessen-horowitz-20b-fundraise

34. Sources: ElevenLabs is in early talks for a 2027 funding round at a $33B target valuation, up from $22B in September; its annual recurring revenue is now $700M
   Bloomberg — https://www.bloomberg.com/news/articles/2026-11-25/elevenlabs-in-early-talks-for-2027-funding-at-33-billion-value
   > @tradedvc: In 2022, @ElevenLabs raised its first round at a $9 million valuation. It was worth $11B in February and $22B in September. It's now in early talks for a 2027 round at a $33B target. ($9 million to $3
   > @dezfleming: Bill Gurley pls don't crucify me but let's assume ElevenLabs is on track to double YoY to $1.4bn, then this # assumes a 23x NTM rev multiple while Anthropic's estimates are at an 11x NTM rev multiple;
   > @choblin29: 🚨BREAKING: ElevenLabs is in early talks for a 2027 funding round at a $33B valuation, Bloomberg reports. >Jan 2025: $3.3B >Feb 2026: $11B >Sep 2026: $22B The new target is 50% above its valuation just
   > @nmasc_: Scoop: ElevenLabs is in early discussions to raise at a $33 billion valuation as revenue continues to soar. w/ @TomMackenzieTV, @yazhous & @RebeccaTorrenc5 https://www.bloomberg.com/...
   Also: Tech Funding News, PYMNTS.com

35. Every, a media company that provides consulting services to help companies become AI-native, raised a $17.5M Series A at a $110M post-money valuation
   Allie Garfinkle / Fortune — https://fortune.com/2026/11/25/every-raises-17-5-million-110-million-valuation-betting-venture-backed-media-can-work/
   > @ajaymehta: So well deserved - congrats to the @every team, which has been on a generational run the last couple years. (Also, not sure it gets better than @danshipper x @beyroutey)
   > @itsurboyevan: i'm proud of my time at @every, but @danshipper @katelaurielee and @bran_don_gell have taken it bigger and better than i ever dared to imagine. this raise is just external proof of what the P&L alread
   > @naveennaidu_m: Super proud to be part of this team!
   > @poojary_yash: “there's no money in poetry and there's no poetry in money.” - Robert Graves hard disagree. i'd say things start to get real poetic around $17.5m. help us put this money to better use than a SOHO offi
   > @kplikethebird: Models and humans are better together. @every is betting on it, and so am I.
   Also: Every

36. Anthropic details migrating its Messages API, the primary way customers access Claude, from Python to Rust, and using the Python service to verify the migration
   Anthropic — https://www.anthropic.com/research/migrating-api-to-rust
   > @anthropicai: We recently migrated our Messages API from Python to Rust. On our engineering blog, we share how we used the existing service to verify the new one, with teams of Claude agents tracking down and fixin
   > @katelyn_lesse: this migration was the coolest thing ive ever seen an engineering team pull off. our api serves all of claude's tokens, across our api customers and our own apps. and its nondeterministic! imagine swa
   > @gergelyorosz: How did Anthropic rewrite the API all Claude tokens from Python to Rust, why did eng teams …
   > @amasad: Large scale software migration is now viable provided you can verify the results. This is exceptionally important given the aging software systems running critical infrastructure.
   > @unusual_whales: Anthropic says it cut CPU usage per request by about 70% and memory usage by more than 80% after migrating its Messages API from Python to Rust, with Claude writing much of the code. Median time to fi
   Also: The Pragmatic Engineer, InfoWorld, The Neuron

37. US stocks clawed back steep losses on Wednesday; the Nasdaq 100 closed down 0.6%, recovering from an early drop of as much as 4.7%, and Nvidia dropped 3.9%
   Financial Times — https://www.ft.com/content/705eb84c-801d-4a96-b908-e366511e886a
   > @akramsrazor: $meta the real winner in all this
   > @stocksavvyshay: $META just went green 😳
   > @sixsigmacapital: I'd probably rather own $META at 1.5T than $ANT at 1.2T
   > @thestalwart: A lot of people have been making December 2018 comparisons lately (I think it's a mediocre analogue for a few reasons). But it was (according to ChatGPT) the last time we had a longer streak of red ca
   > @thestalwart: $QQQ is very close to Friday's lows. Meanwhile, we're looking at 9 straight days of the index closing lower than where it opened.
   Also: Bloomberg, Bloomberg, CNBC, Bloomberg, New York Times, The Irish Times, The Business Times, Sky News, +7 more
