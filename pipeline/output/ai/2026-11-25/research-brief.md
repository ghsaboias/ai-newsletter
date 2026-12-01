# Research — News Cluster

Search for news **events that occurred** between **2026-11-24 10:00 BRT** and **2026-11-25 10:00 BRT** (a 24-hour window). Produce a JSON file of verified stories with sources. An event belongs in this window if it *happened* during it — announcements, launches, deals, incidents. Articles covering the event may be published slightly after the window closes; that's fine as a source, but the underlying event must fall within it. One exception, the **agenda**: an event scheduled to happen before the next edition goes out (2026-11-26 10:00 BRT) — see the Agenda rule below.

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
- **Recency — the *event*, not the article.** The underlying event (announcement, launch, deal, signing, incident) must have *happened* within the window (2026-11-24 10:00 BRT to 2026-11-25 10:00 BRT). A fresh *article* is not a fresh *event*: a write-up published today that only repackages an older or long-known project — specs that have been circulating, a buildout already public, a deal signed weeks ago — does **not** qualify. Before you include a story, name the dated in-window event behind it; if the newest concrete event you can point to predates the window, **drop the story**. Sources published shortly after the window closes are fine, but the event must fall inside it.
- **Agenda — what happens before the next edition.** A high-profile event in your beat with a set date between now and 2026-11-26 10:00 BRT (a launch, a vote, a ruling, an earnings release, a keynote, a summit) qualifies when its latest concrete confirmation (date set, license granted, vehicle on the pad, final schedule published) falls in the window. The reader opens the edition before the event and should know it is coming. Write it as a preview: what is planned, when (with the time and timezone from the source), and what is at stake. Add `"scheduled_at"` (ISO 8601 with offset) to the story. A launch, test or vote that is the first of its kind or the next step of a story the newsletter follows is high-profile; routine ones are not.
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
2. **Landscape scan**: Review the Techmeme scan, then run 5 searches to fill gaps. One of the 5 is the **agenda search**: what in your beat is scheduled between now and 2026-11-26 10:00 BRT. Stop searching.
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

**Date:** 2026-11-25
**Research window:** 2026-11-24 10:00 BRT → 2026-11-25 10:00 BRT (24h)
**Agenda horizon (next edition):** 2026-11-26 10:00 BRT

**Previous edition headlines (2026-11-24 — skip unless genuinely new development):**
- anthropic-openai-staff-unreleased-models-too-powerful-axios: Anthropic and OpenAI staff say internal models may be too powerful to ever release
- meta-muse-ai-agent-uk-launch-cma-ico: Meta launches its Muse AI agent in the UK as the CMA and ICO put it under watch
- anthropic-claude-ship-agents-review-fix-approve-prs: Anthropic's Claude Ship lets agents review, fix and approve GitHub pull requests
- openai-cisco-shirudo-gpt-6-cyber-948-kernel-bugs: OpenAI and Cisco open-source Shirudo, letting AI agents shield live Linux systems from exploits
- musk-spacex-falling-behind-ai-sell-compute-anthropic: Musk told staff SpaceX is falling behind in AI and renting compute to rivals pays more
- openrouter-drops-together-phala-novita-prompt-leaks: OpenRouter drops three AI inference providers after Dragos test shows user prompts leaked
- ex-openai-engineer-alfozan-recordings-foreign-government-filing: Prosecutors say ex-OpenAI engineer recorded dozens of meetings, including one with a foreign government
- trump-i-made-the-deal-huang-nvidia-compliance-officer-congress: Trump says 'I made the deal' on Huang's return; Nvidia adds compliance chief as Congress digs in
- us-entity-list-megaspeed-alibaba-apex-singapore-wong: US blacklists Megaspeed and an Alibaba Singapore unit over AI chip diversion; Alibaba calls it 'erroneous'
- hpe-q4-revenue-up-50-servers-nearly-double-ai-backlog: HPE revenue jumps 50% to $14.5B as server sales nearly double; AI backlog hits record $10.5B
- tsmc-files-texas-22-6b-2nm-fab-brazos-county: TSMC files for tax break on a $22.6B 2nm fab in Texas, says it decides Texas vs Arizona
- xiaomi-q3-revenue-falls-third-quarter-memory-crunch: Memory crunch hits Xiaomi: revenue falls for a third quarter, net profit down 68%
- embo-110m-seed-a16z-robot-world-models: Embo raises $110M seed led by a16z to build world-model 'brains' for humanoid robots
- xpeng-ai-day-nov-25-iron-humanoid-preview: XPeng's AI Day on Wednesday in Guangzhou puts its IRON humanoid on stage live
- iran-hormuz-mines-tankers-hatami-close-further-us-sanctions-qatar: Iran says tankers hit Hormuz mines under US escort and orders the strait closed 'further day by day'
- eu-22nd-sanctions-package-russia-swift-60-banks-athletes-ex-combatants: EU proposes 22nd Russia sanctions package: 60 banks off SWIFT, bans on athletes and ex-soldiers
- fda-giredestrant-first-new-early-breast-cancer-hormone-therapy-20-years: FDA clears first new hormone therapy for early breast cancer in 20+ years and first LGMD drug
- novartis-leqvio-orion-4-first-sirna-cardiovascular-outcomes-win: Novartis's twice-yearly Leqvio cuts heart events in first outcomes trial of an siRNA drug
- ariane-6-launches-36-amazon-leo-satellites-after-vulcan-failure: Ariane 6 launches 36 Amazon Leo satellites, Amazon's first launch since the Vulcan failure
- wall-street-best-day-since-april-2025-fed-hike-priced-dollar-19-month-high: Wall Street posts best day since April 2025; traders price a near-certain December Fed hike
- doj-forfeiture-1-1b-usdc-binance-hack-north-korea-lazarus: US moves to forfeit $1.1B in stablecoins North Korean hackers stole from Binance
- trump-up-to-15m-nvidia-stock-gain-after-huang-return: Trump made up to $15M on Nvidia stock after intervening to bring Huang back, Guardian reports
- south-korea-russian-military-aircraft-air-defense-zone-shelter-alert: Russian military aircraft enter South Korea's air defense zone; island residents told to take shelter

**Pre-research scan** (Techmeme, fetched once for all three clusters — review before searching):

# Techmeme — 45 stories

1. Trump says a pardon for Jensen Huang is “always an option” but likely unnecessary, and it's “probably not too late” for the US to take an equity stake in Nvidia
   New York Post — https://nypost.com/2026/11/24/us-news/trump-leaves-door-open-to-jensen-huang-pardon-and-urges-him-not-to-plead-5th-to-congress-next-week/
   WASHINGTON — President Trump told The Post in an exclusive interview that he's willing to pardon Jensen Huang …
   > @senschumer: The Trump Administration's rush to reinstate Jensen Huang underscores the need for Congress to act. Trump is putting his own financial interests and the needs of his billionaire buddies before our nat
   > @scottlincicome: Reminder: no US law expressly authorizes this possible move or any of the 41 - FORTY ONE - equity stake deals Trump has already done.
   > @kobeissiletter: BREAKING: President Trump says he is willing to pardon Nvidia, $NVDA, CEO Jensen Huang “if necessary,” per NY Post. Trump also tells Jensen Huang not to plead the 5th at his congressional testimony ne
   > @rokhanna: There's so much anger in this country because people see that if you're rich and powerful, you get to play by a different set of rules. Jensen Huang has become a symbol of elite impunity.
   > @dowdedward: Great optics. 🤦🏻‍♂️
   Also: CBS News, The Hill, CNBC, The Guardian, finbold.com, Blue Virginia, Washingtonian, NBC News, +11 more

2. Nvidia's board reinstating Jensen Huang as CEO under pressure from President Trump represents “another installment of his regrettable state capitalism”
   Wall Street Journal — https://www.wsj.com/opinion/nvidia-jensen-huang-donald-trump-130e644c?st=U9EhS6
   Restoring Jensen Huang as CEO will have major national security and political costs. — The Nvidia soap opera took another …
   > @farrmacro: So all Trump did with the Jensen move was convince small investors that the water was safe when it wasn't. Cheerleading people into bad investment decisions isn't “patriotic”. Free markets will always
   > @mheinz16: Sometimes when he talks about Xi “ruling with an iron fist”, he seems almost giddy. Giving orders to companies is also one of the reasons that Trump loves tariffs. He likes threatening businesses and 
   > @marcaross: The WSJ editorial page calls Huang's return “state capitalism” with national security and political costs. When the WSJ and the Washington Post agree, pay attention. https://www.wsj.com/...
   > @cameroncorduroy: *beginning* to understand are we?
   > @michaels_saa: Nvidia, Episode 8, Season 1: “the heavy cost that Mr. Trump's intervention will exact on the rule of law and national security. Mr. Trump is signaling that export controls are notional, & national sec
   Also: TechCrunch

3. Experts say Trump effectively overrode Nvidia's board, and reinstating Jensen Huang before its probe ends could invite shareholder suits and political scrutiny
   New York Times — https://www.nytimes.com/2026/11/23/technology/jensen-huang-nvidia-board-trump.html?unlocked_article_code=1.S1E.egnY.QfAUEI4qFyhS&smid=tw-share
   > @timsweeneyepic: @JeffSonnenfeld @FortuneMagazine Is lack of candor a factual statement though? All we saw on that claim was articles citing “sources familiar with the board's deliberation”, but many similarly source 
   > @gtconway3d: “Rarely in American business have directors removed a chief executive over graver allegations. Huang misled his board about personal relationships, including one with the leader of a major customer wh
   > @annmarie: Republican @SenMcCormickPA tells us Trump's intervention with the Nvidia board to reinstate Jensen Huang could create a “slippery slope.” “I am worried about the precedent of the executive branch gett
   > @tripgabriel: Jensen Huang's Return Shows How Nvidia's Board Was Neutered “It makes the board look like lackeys of the president and therefore raises obvious questions of whether they really are good stewards of bo
   > @stengel: For the 10,000th time during the Trump era, I'm surprised that there are not more resignations in protest. The Nvidia board unanimously accepted Huang's resignation on 11/18 for “behavior inconsistent
   Also: Don't Worry About the Vase, The Economic Times, HuffPost

4. Trump's tech allies reasserted their power in DC by lobbying the president to defy US intelligence agencies and pressure Nvidia to reinstate Jensen Huang as CEO
   Financial Times — https://www.ft.com/content/a1374617-d3a2-415a-8490-72b164eefc0e?accessToken=zwAAAaKpDeKzkdOhN0YX06JBWtOEkHKxZO78DgE.MEYCIQC20odQ4zY1U8iIgkVD5IVLhSbUTBTjr-BKZ9wSav2YrQIhAMfUbHyidQp6-umi3c3PLhqXoNSMxZwNavXWo8wcaQUa&segmentId=7d4bcc2e-e664-92ba-62e3-5590579f1902
   Also: Mashable, Silicon UK

5. Sources: US intelligence officials told congressional aides Alice Huang wasn't directed by China's MSS on Jensen Huang affair, but may have passed intel to MSS
   New York Times — https://www.nytimes.com/2026/11/24/us/politics/intelligence-nvidia-affair-congressional-briefing.html?unlocked_article_code=1.TFE.MS4i.jx4l5m-ldOYd&smid=url-share
   > @zkarlinn: Ah! Well in that case...
   > @robbiegramer: “The intelligence officials told the group there was no evidence she was directed by [Chinese intelligence] to initiate an affair with Mr. Huang, though they did not dispute that she passed intelligen
   > @mpolymer: What matters in article below ..."....they did not dispute that she passed intelligence back to the agency after the affair began." Officials Brief Congressional Staff on Intelligence Surrounding Nvid
   > @jojjeols: Heart of the matter: “The intelligence officials told the group there was no evidence she was directed by that agency to initiate an affair with Mr. Huang, though they did not dispute that she passed 
   > @lrozen: “The briefing on Tuesday for congressional aides continued, behind closed doors, the public pattern by the administration of seeking to minimize any damage to Mr. Huang and Nvidia from the episode.”
   Also: Tom's Hardware, Wired, Alternet.org, Fortune, Bulletin of the Atomic …, orfonline.org, Raw Story

6. Jensen Huang was reinstated because his failure to build a management structure fit for Nvidia's size, plus Trump's support, left Nvidia with no other options
   Robert Armstrong / Financial Times — https://www.ft.com/content/611430d0-9aec-4e5e-95d7-615e86f692ce?accessToken=zwAAAaIN0Dg6kc9hFDDQmuxOXtOV12FehvaSzg.MEUCIH4bbkfWy63pk-Xp-zO034ya7sPPUY31qsEmWAonwMiYAiEAjq9EnBc-CjRb-tH7fq3b4ZDurNrYht5g6NCUWzd4aAA&segmentId=e95a9ae7-622c-6235-5f87-51e412b47e97&shareId=7a634a5c-6c03-492a-8b55-763c32ceb632&shareType=enterprise&syn-25a6b1a6=1
   > @scottlincicome: Great point here from the WSJ editorial board: https://www.wsj.com/... [image]
   > @omooretweets: my heart goes out to the people whose pensions and retirement accounts were put at risk by the Nvidia smear campaign I know the feeling of trying to build generational wealth while someone else is try
   > @eksymons: “Nvidia had no board chair/independence, no succession plan. Its org chart is a mirror of the Chinese Communist Party's: a mess of arrows all leading to one man. Huang was reinstated bc his failures, 
   > @rbrtrmstrng: Nvidia took Jansens back becasue his failures left the company no choice. And irony worthy of Shakespeare! https://www.ft.com/...
   > @carlquintanilla: “.. People who subscribe to a messianic view of leadership either cast themselves as messiahs or are positioned to benefit from them. They are not friends to citizens, nor to shareholders.” @rbrtrmstr
   Also: Techdirt, Alternet.org, The Guardian, Livemint, Axios, CNN, Yahoo Finance, KEYE, +10 more

7. President Trump finds himself isolated in DC over his moves to reinstate Jensen Huang as even some of his staunchest allies vow to probe Huang and Nvidia
   CNBC — https://www.cnbc.com/2026/11/24/trump-jensen-huang-nvidia.html
   > @mccormickprof: I don't know about others, but President Trump's intervening to get the NVIDIA board to rehire Jensen Huang strikes me as out of line. Had Barack Obama done something like this, conservatives—includin
   > @saddamscribe: Republicans Break With Trump Over Jensen Huang. Sen. Kevin Cramer, R-ND, said that while Nvidia would bear the “legal and reputational” risk of rehiring Huang, “the national security risk is passed al
   > @junkscience: John Curtis is not really a Republican. But Tom Cotton is. https://www.nytimes.com/... via @NYTimes
   > @dianacialino: Republicans Break With Trump Over Jensen Huang. It was a rare instance of the G.O.P. pushing back on the president and threatening to use its oversight and legislative power to challenge his administr
   > @fly_sistah: Congressional Republicans on Monday harshly criticized Nvidia's decision to reinstate Jensen Huang as chief executive & Trump's personal intervention on his behalf. Trump made up to $15 millon on Nvid
   Also: Reuters, Alternet.org, Washington Examiner, Washington Post, Telegraph, Daily Kos, The Colorado Sun, صوت …

8. Sources: Jensen Huang says Nvidia doesn't need a succession plan because it operates a unique business model and such a plan would create unnecessary hierarchy
   CNBC — https://www.cnbc.com/2026/11/24/jensen-huang-nvidia-employee-meeting.html
   Nvidia CEO Jensen Huang on Tuesday struck a conciliatory and remorseful tone while leading his first employee meeting since being reinstated …
   > @coopercooperco: the most I've Learned Nothing man of all time
   > @ruima: Okay, Jensen, that is NOT the lesson we all learned [embedded post]
   > @danprimack: 🤦🏻‍♂️
   > @pplsartofwar: Nvidia's “no succession plan, our model is unique” defense is one of the oldest moves in political life. …
   > @caseynewton: Sources: Ozymandias said he doesn't need a succession plan because his works are mighty and cause despair
   Also: TechCrunch, World Politics Review, Raw Story, Storyboard18, Financial Times, NBC News, The Indian Express, Korea JoongAng Daily

9. Jensen Huang says he is back not as a “tech bro” or due to Trump's pressure, but because Nvidia's board “evaluated the entire situation” and “gathered facts”
   New York Times — https://www.nytimes.com/2026/11/24/technology/jensen-huang-apology-nvidia-ceo.html?unlocked_article_code=1.S1E.xNC-.8GeedDSv6d1J&smid=url-share
   A day after returning to his company, Mr. Huang acknowledged that he violated Nvidia's code …
   > @asfleischman: How do I bet money he's banging the therapist
   > @cljack: HEARTWARMING: Jensen Huang becomes the first Asian dad in history to go to therapy
   > @arcticinstincts: The therapist that was assigned to Jensen:
   > @madhavchanchani: “Huang insisted that he wasn't reinstated because he's a “tech bro” who's above the law.”
   > @chrislhayes: It's always funny how in any situation, Trump always far and away the most degenerate actor in it. Huang at last has the good sense to act contrite and not post a meme of himself triumphantly waving a
   Also: The Verge, Tom's Hardware, The Guardian, Cele|bitchy, Bloomberg, BBC, Storyboard18, Mashable, +5 more

10. In an Nvidia all-hands, Jensen Huang apologized for violating Nvidia's code of conduct, saying he is in therapy after making “very serious personal mistakes”
   Paresh Dave / Wired — https://www.wired.com/story/jensen-huang-apologizes-to-nvidia-employees-in-first-all-hands-since-his-return/
   Nvidia CEO Jensen Huang told employees on Tuesday that the company's code of conduct allows room for a “second chance …
   > @rollrhu: Jensen Huang said he's in 90 minutes of therapy a day. https://www.wired.com/story/jensen- huang-apologizes-to-nvidia-employees-in - first-all-hands-since-his-return/
   > @alexshultz: The good news is every famous guy who's said this as a means of deflating public pressure has meant it. They go to I'm Sorry Therapy and they're awesome afterwards. Their behavior is completely differ
   > @edludlow: Our reporting from Nvidia's all-hands today: Jensen Huang apologized to employees, acknowledged violating Nvidia's code of conduct and said he had let them down. He thanked Colette Kress for leading t
   > @kyliejanekremer: ...Jensen Huang is now in therapy and issuing apologies? Since when is therapy a substitute for corporate accountability or addressing legitimate national security concerns? And now he's publicly than
   > @davidcorndc: I am so glad to hear that Jensen is getting the help he needs. This whole affair must have been so trying for him. Let's hope that his health care coverage has been restored and that it covers mental 
   Also: Wall Street Journal, The Verge, Implicator.ai, Newser, Political Wire, Capital Brief, Wall Street Journal, Times of India, +5 more

11. Jensen Huang's return is greeted with relief in China, with state media saying “The king is back!”, as Asian stocks jump; Taiwan hailed him as a hometown hero
   Washington Post — https://www.washingtonpost.com/world/2026/11/24/king-is-back-huangs-return-nvidia-is-greeted-with-relief-asia/
   > @zichenwanghere: Glad to share a few observations on the case of Jensen Huang in @washingtonpost https://www.washingtonpost.com/ ...
   > @joshuaqyang: Meanwhile in Taiwan... https://www.washingtonpost.com/ ... [image]
   Also: Seoul Economic Daily, Anadolu Ajansı …

12. OpenAI publishes a preprint that claims to prove that the matrix multiplication exponent (ω) is exactly 9/4, addressing a major open problem in mathematics
   alphaXiv — https://www.alphaxiv.org/abs/2611.matrix-multiplication-exponent-lower-bound
   Multiplying two $n\times n$ matrices produces $n^2$ output numbers, yet computing each one as a separate dot product costs on the order of $n^3$ operations.
   > @deedydas: OpenAI just dropped a 111-page proof of a 57-year old math problem: the matrix multiplication exponent (ω) is exactly 9/4. This problem ranks #31 on ProofAtlas' top 500 open problems in math and is ar
   > @andrewcurran_: OpenAI has posted their own VP ≠ VNP proof in response to Anthropic's, and says their result ‘was obtained on November 6, 2026.’ Two weeks ago. The ETH papers were also released in an similar oneupman
   > @harrystoltz1: If these results hold, (there's a Lean proof!) it seems that Valiant's entire arithmetic hierarchy is indeed separated: 𝖵𝖥 ⊊ 𝖵𝖡𝖯 ⊊ 𝖵𝖯 ⊊ 𝖵𝖭𝖯 Arguably more impressive than the October drop
   > @shiv_kampani: another incredible result🚨 from oai. matrix multiplication cannot be done in quadratic (n^2) time. it requires n^(9/4) time!!!!! some background on why the difference between 2 and 2.25 is significant
   > @mariokrenn6240: wowwww...
   Also: OpenAI on GitHub, GitHub, Unite.AI, ProofAtlas, RuntimeWire

13. Sources: the CIA, ODNI, and NGA found a breach of an open-source intelligence system that exposed some unclassified info; hackers likely used AI tool Artex
   New York Times — https://www.nytimes.com/2026/11/24/us/politics/spy-agencies-computer-network-breaches.html?unlocked_article_code=1.S1E.8Ak8.1m2taItvN8OT&smid=url-share
   The intrusion affecting the C.I.A. and the Office of the Director of National Intelligence comes amid heightened concerns about cybersecurity.
   > @ddimolfetta: Update here: ARTEX, an AI-cyber tool that's become a recent popular tool for hackers, is believed to have been used in the breach. ALSO: Hackers recently used ARTEX to assist in intrusion into DOD's C
   > @c_c_krebs: If it's internet-facing, it's getting scoped by ARTEX. Mostly low impact so far. The fix isn't fewer doors, it's no doors: move sign-in to the edge and take your apps off the internet. H/t: @patopet
   > @aishahhasnie: the FBI had just warned about ARTEX
   > @jasonleopold: NOTE: CIA holds a ton of unclassified material but it is still shrouded in secrecy and withheld from disclosure by the agency (such as in response to FOIA requests) citing the CIA Act
   > @alexinexxx: big day for terry davis
   Also: 404 Media, CNN, Associated Press, Nextgov/FCW, Kotaku, CyberScoop, France 24, Neowin, +4 more

14. The US Treasury's FinCEN says it is investigating a cybersecurity incident that “resulted in unauthorized access to a limited subset of its systems”
   Lauren Feiner / The Verge — https://www.theverge.com/policy/1041957/fincen-treasury-cybersecurity-incident
   FinCEN's alert comes in the wake of a reported breach of unclassified information at US spy agencies, including the CIA.
   Also: Bloomberg, CyberScoop, International Business Times, Washington Post, The Decoder, WPXI-TV, VARINDIA, Newsweek, +4 more

15. A US jury finds Huawei guilty of conspiracy to steal trade secrets and bank fraud but acquits it of the most severe charge of criminal racketeering conspiracy
   Associated Press — https://apnews.com/article/huawei-racketeering-trial-verdict-b39ac780e2e31140015a1be02f0329ab
   A U.S. jury convicted Chinese tech giant Huawei Technologies on Tuesday of conspiracy to steal trade secrets and bank fraud …
   > @jwupacific: The Pentagon lists Huawei as a “Chinese military company.” On Tuesday a Brooklyn jury convicted it of conspiring to steal American trade secrets, bank fraud and Iran sanctions violations. Huawei Techn
   > @c__herridge: CHINESE TECH GIANT: CONSPIRACY TO STEAL AMERICAN TRADE SECRETS TO BENEFIT IRAN via @TheJusticeDept Chinese Tech Giant Huawei and several of its subsidiaries have been CONVICTED... - Sanctions Violatio
   > @mont_jiang: Literally nobody gives a shit.
   > @hbendaas: According to this logic, when a US company trades with an Israeli settlement they are evading Irish sanctions
   > @therickwilson: No. WEI.
   Also: US Department of Justice, Tom's Hardware, DatacenterDynamics, Fortune, Huawei, Wccftech, NBC News, Washington Examiner, +22 more

16. Anthropic rolls out “Install as app” in beta, which turns Claude artifacts into Mac and Windows apps with notifications, optional full computer access, and more
   Claude — https://claude.com/resources/articles/install-as-app
   Open the artifacts you use every day like any other app, and let them do more on your computer
   > @claudedevs: You can now install Claude artifacts as desktop apps on Mac and Windows. Ask Claude to build an artifact, click “Install as app”, and open it like any other app. It can use your connectors and, if you
   > @malay4product: Everyone is sharing this video. Very few people are explaining what it means for someone who doesn't write code. So let me try. Until now, when you asked Claude to build something, you got an artifact
   > @_simonsmith: Damn. One of the things I love about Muse is being able to create personalized apps. This takes it a step further, putting apps on my desktop. If we can bring this all together, something like Claude 
   > @tokengremlin: Holy shit!!!!!!!!!!
   > @argofowl: pretty fun you can actually give these apps access to your real files on your computer (anthropic staff already built an image editor and a folder organiser with it), and it's rolling out to free clau
   Also: Claude, MacRumors, PCMag, Moneycontrol, 9to5Mac, AppleInsider, TestingCatalog AI News, iThinkDifferent, +7 more

17. US court documents detail a Commerce Department pressure campaign on Intel to acquire a 10% equity stake in 2025, warning rejection would carry “consequences”
   Noah Shachtman / Wired — https://www.wired.com/story/inside-trumps-demands-to-another-chips-ceo/
   Donald Trump's dealings with Intel reveal yet another a government-led pressure campaign involving a private company, court documents show.

18. Sources: the EU plans to mobilize up to €50B for its Sovereign Tech Equity Fund to make long-term, high-risk bets on European AI and quantum computing companies
   Barbara Moens / Financial Times — https://www.ft.com/content/53d4b629-7ae4-4d63-ac37-e773b1dd3af0
   Brussels plans to take stakes in AI and quantum computing companies to try to bolster Europe's technological independence
   > @jameswise: It's great to see Europe committing more capital to it's most innovative companies & the infrastructure around them - how countries respond to this technological moment will define them for generation
   > @noah_gordon_: The EU is planning a “€50bn” tech fund. (It's mobilised money, with only a few billion of public funding.) The US is planning a $15bn loan to a AI & robotics company for defense. (It's real money, for
   Also: RTÉ, CoinDesk, Tech.eu, Cointelegraph, Silicon Republic, Reuters, Euronews, Implicator.ai, +3 more

19. Sources: Meta and Amazon are discussing a potential deal to connect Muse to Amazon, ending Amazon's block; any deal would require a sign-off from both CEOs
   Sebastian Herrera / Fortune — https://fortune.com/2026/11/25/exclusive-amazon-meta-talks-deal-muse-ai-shopping-agent-blockade/
   Amazon and Meta Platforms are in ongoing discussions over a potential deal to connect Meta's popular Muse AI agent …
   > @juokaz: Walmart and Muse are about to launch the first agent-to-agent agentic commerce integration. Muse will use Walmart's MCP to get products, create carts and place orders, but it will talk to Walmart's Sp
   > @sytaylor: Merchants. Launch your MCP
   > @tweetsbycolin: I think we're this close 🤏 from considering MCP Servers to be agents themselves
   > @noyesclt: Great share. This is how specialized agents should work. Funny that Google (cloud) has all the capability to do this, but because of economics and the desire to protect Ad revenue, they are constraine
   > @scottew: Agentic commerce WILL work at scale.
   Also: The Drum, Proactive, Bloomberg, Walmart Inc., The Guardian

20. Sources: Muse boosts Meta's ad business by prompting Instagram users to organize saved posts in Muse, reducing shopping friction and increasing advertisers' ROI
   Julia Boorstin / CNBC — https://www.cnbc.com/2026/11/24/meta-instagram-muse-ad-revenue.html
   > @oraclenyse: $META META SAYS MUSE AI BOOSTS INSTAGRAM AD CONVERSIONS — SOURCES - CNBC
   > @cnbc: How Meta is using Instagram to get an ad boost from its Muse personal AI agent https://www.cnbc.com/...
   > @caktusjxck: Meta ( $META ) is using its ad-free Muse personal AI agent to boost Instagram's advertising business by helping users revisit saved products and complete purchases, increasing sales conversions for ad
   > @richlightshed: 🔥 big deal for the utility of @Muse, esp as a shopping agent Discover on Instagram and effortlessly let Muse do the work $META
   > @eric_seufert: I suppose I disagree that the core value proposition of an agent is to serve as a surrogate for a search bar. That's not how agent operators like Muse have presented their value. Worse, that use case 
   Also: Business Insider, Inc.com, Storyboard18

21. Utah prosecutors drop criminal charges against Kalshi and co-founders Tarek Mansour and Luana Lopes Lara, one day after Kalshi halted operations in the state
   Marshall Cohen / CNN — https://cnn.com/2026/11/24/politics/utah-criminal-charges-kalshi-dropped
   Utah prosecutors dropped criminal charges against the prediction company Kalshi and its co-founders on Tuesday, one day after the company halted operations in the state.
   > @yaakovroth: We are pleased that Utah has chosen to dismiss criminal charges against Kalshi, while proceeding with civil litigation. Good faith jurisdictional disagreements should never be criminalized. We stand r
   > @givnerariel: Utah just dropped the criminal charges against Kalshi (and its co-founders). YUGEEEEEE [embedded post]
   Also: Utah Attorney General, Unchained, Inside Bitcoins, The Block, Bitcoin Insider, The Verge, CNBC, The Hill, +3 more

22. Liquid Compute: Asian data centers and neoclouds are seeking US clients to offload excess capacity after new US compute rules, as B300 hourly rental costs fall
   Newley Purnell / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-25/asia-data-centers-sound-out-us-clients-to-replace-china-demand
   Data centers across Asia are racing to offload excess computing power to US buyers after the Trump administration tightened …
   > @ronitrjain: I would expect B300 pricing to continue declining. A staggering number of neoclouds have approached us @liquidcompute looking to remarket long-term B300 capacity originally committed to Chinese-affili
   > @hotaisle: Funny, I just got an email from our friends over at @shadeformai, where prices were going up across a number of their providers. He's so off the mark here it isn't even funny.
   > @snojj25: I disagree with most people on this, there's no market wide GPU glut. Firstly, the $10-20 Bilion Thailand figures floating around is mostly planed investements, not canceled orders. If those projects 
   > @thematictrader: B300 spot is showing early signs of rolling the last few days. Continuing to monitor the spot markets as a signal.
   > @jackzampolin: Woooooooooooof turns out the entire us economy was held up by selling gpus to China
   Also: Financial Times, RuntimeWire

23. Chinese vendors in Shenzhen's Huaqiangbei market still sell US-restricted Nvidia hardware, quoting $3M+ for Blackwell B300 servers, up from $2M two months ago
   Joshua Yang / Washington Post — https://www.washingtonpost.com/world/2026/11/25/top-nvidia-chips-are-still-offer-china-despite-us-ban/?pwapi_token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWFzb24iOiJnaWZ0IiwibmJmIjoxNzk1NTgyODAwLCJpc3MiOiJzdWJzY3JpcHRpb25zIiwiZXhwIjoxNzk2OTY1MTk5LCJpYXQiOjE3OTU1ODI4MDAsImp0aSI6ImRjN2IwMDllLWFkMzEtNDViZC1hNDBlLTdiZTZkY2QyYjgyOSIsInVybCI6Imh0dHBzOi8vd3d3Lndhc2hpbmd0b25wb3N0LmNvbS93b3JsZC8yMDI2LzExLzI1L3RvcC1udmlkaWEtY2hpcHMtYXJlLXN0aWxsLW9mZmVyLWNoaW5hLWRlc3BpdGUtdXMtYmFuLyJ9.jF3hc_e28ZcCrJ5Y8OmlgXSYteCO7jDAMSZ9yQp6kJg&itid=gfta
   > @joshuaqyang: Takeaways from our hunt for Nvidia chips in China: - GPUs have ~5x gray market markup (B300 server is $3M in China vs 600k in US) - Vendors feel the squeeze. A B300 server was $2M 2 months ago - It's 
   > @sunlorrie: Top Nvidia chips are still being sold in China, despite U.S. ban Though black-market prices have surged amid the turmoil around Nvidia CEO Jensen Huang, traders in Shenzhen persist in hawking the comp
   > @joshuaqyang: My latest: Amid the Jensen Huang news, WaPo sent me to shop for export-controlled Nvidia chips in Shenzhen... here's what I found https://www.washingtonpost.com/ ...
   > @kyleichan: The gray market price of Nvidia's powerful Blackwell AI chips is going up in China. A server with 8 B300 GPUs sells for $3 million now in Shenzhen. Glad to share my views for this piece by @joshuaqyan
   > @chriscoons: Wow. This confirms what we have long feared, that the Trump Administration sacrificed our national security to let China get what it wants most: access to our advanced chips. It's hard to imagine anyt
   Also: Wccftech

24. OpenAI says GPT-6 models can design new protein shapes and sequences using only reasoning and code, without calling specialized biology models to generate them
   OpenAI — https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities
   - Our GPT-6 family of models can design new protein shapes and the sequence of their chemical building blocks using only reasoning and code …
   > @chrishayduk: The results in this preprint have made me update my beliefs about the future of AI in biology more than anything else I've seen so far. Six months ago, I would have thought that specialist models in b
   > @openai: We're sharing a new preprint showing wet lab validation of intrinsic protein design capabilities of the GPT-6 family of models. Our models can design new protein shapes and sequences using reasoning a
   > @openai: In a separate experiment, GPT-6.2 designed new sequences for three shapes it had previously designed. 14 of 107 proteins made with the new sequences showed binding in the wet lab. GPT-6.2 also redesig
   > @adibvafa: When we started BioReason, our vision was to see a future in which frontier LLMs would understand biological modalities, design novel sequences and understand their function. It's been just over a yea
   > @openai: Scientists design proteins to develop new biotechnologies and potential medicines. The challenge is turning a goal, such as blocking a signal involved in disease, into a protein with the shape and seq
   Also: OpenAI

25. Sources: Samsung and SK Hynix agree to adopt parts of YMTC's “Xtacking” tech for 3D NAND flash via cross-licensing deals, signaling YMTC's rapid tech progress
   Nikkei Asia — https://asia.nikkei.com/business/tech/semiconductors/china-s-ymtc-boosted-by-samsung-and-sk-hynix-adopting-its-memory-technology
   TAIPEI/PALO ALTO/SEOUL — The world's top memory chipmakers, South Korea's Samsung Electronics and SK Hynix …
   > @jukan05: Nikkei Asia reported that South Korea's Samsung and SK Hynix had agreed to cross-license technology with YMTC, giving both companies the option to use elements of Xtacking, a stacking technology devel
   Also: Tom's Hardware, The Elec

26. Dell reports Q3 revenue up 103% YoY to $54.94B, above $49.32B est., and raises its annual revenue and profit forecasts for the third time in 2026; DELL falls 8%
   Reuters — https://www.reuters.com/business/dell-lifts-annual-forecasts-after-record-quarter-surging-ai-server-demand-2026-11-24/
   Dell Technologies (DELL.N) on Tuesday raised its annual revenue and profit forecasts for the third time this year …
   > @dell: 📈 Q3FY27 earnings: Record revenue, record EPS and record Q3 cash flow from ops reflect the strength of our operating model, competitive advantages, speed to market and ability to drive scale. These st
   > @johntinsmanaot: Dell Earnings: $DELL PE Ratio: 8.5 = 300/(8.82*4) This quarter markets record earnings of $8.82, up 287% yoy as datacenter build continues to power the company higher. I really like what I see here, a
   Also: Bloomberg, Seeking Alpha, CNBC, Dell Technologies, Inc., The Register, Bloomberg, MarketWatch, Investor's Business Daily, +1 more

27. Walmart says Kalyan Krishnamurthy, CEO of Walmart-owned Flipkart, India's largest online retailer, plans to leave on December 4 and names its CTO as interim CEO
   Sankalp Phartiyal / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-25/flipkart-ceo-to-exit-after-transforming-walmart-s-india-play
   Flipkart Chief Executive Officer Kalyan Krishnamurthy, a key architect of the company's rise to become India's No. 1 online retailer …
   > @jagmeets13: Kalyan Krishnamurthy, who helped steer Flipkart through Walmart's acquisition in 2018, is leaving the Indian e-commerce giant after more than 11 years. It's a major leadership change as Flipkart navig
   Also: TechCrunch, Finimize, Business Today, Times of India, The Economic Times, MediaNama, Moneycontrol, Channel NewsAsia, +5 more

28. VW's ID. Era 5S sedan, built in China for China with VW's most advanced automated-driving system, reflects China's rise as a source of cutting-edge auto tech
   Bloomberg — https://www.bloomberg.com/news/articles/2026-11-25/vw-s-18-000-self-driving-sedan-shows-how-china-leads-on-car-tech
   Developers in the world's biggest auto market are building the software and cars VW needs to better compete globally.
   > @business: China remains a competitive headache for Volkswagen, but it's also becoming a breeding ground for the technology the carmaker needs to fight back https://www.bloomberg.com/...
   Also: Motor1.com, CAR magazine website

29. Tidal will ban fully AI-generated music starting December 9 and says such content accounted for ~43% of tracks distributed to its platform over the past 90 days
   Ethan Millman / The Hollywood Reporter — https://www.hollywoodreporter.com/music/music-industry-news/tidal-bans-wholly-ai-generated-music-1236762171/
   The service said Tuesday that more than 60 percent of new tracks uploaded to its service on Nov. 6 were fully AI-generated songs.
   > @tidal: Tidal Is Deleting, Rejecting, and Banning Fully AI-Generated Music
   > @rsa: A few months ago, @Tidal tagged and demonetized all wholly AI-generated tracks to protect the authenticity of real artists. But that's enough, as 43% of tracks distributed to us in the last 90 days ha
   > @tidal: Bye AI music. Starting December 9.
   > @matdryhurst: I honestly think this is sensible, and welcome as a forcing function to migrate AI first musicians off streaming where they won't have the kind of control or degrees of experimentation they will have 
   > @kagimusic: HUGE win for human music Spotify still dominates, so let's support platforms like TIDAL that actually do something about AI slop hopefully they can get a free tier going soon!! pls RT them so more ppl
   Also: Ars Technica, RuntimeWire, The Verge, TechCrunch, SammyGuru, Variety, The Guardian, Paste, +3 more

30. Tether and Circle freezing $2B+ in crypto after Binance's $6.3B hack shows their centralized control and a shift from Circle's reliance on slow court orders
    — https://www.bloomberg.com/news/articles/2026-11-24/behind-binance-hack-a-reckoning-over-who-controls-crypto
   > @ryanjamesweeks: The Binance hack shone a spotlight on the control stablecoin issuers can exert over their tokens, should they choose to. Circle acted uncharacteristically swiftly to freeze more than $1 billion. This 
   > @ryanjamesweeks: Tether has frozen about $8 billion of USDT to date, after roughly doubling the total this year. But who decides whether to freeze funds, and when to reissue them to victims? A few months ago, @olgakha
   > @ryanjamesweeks: A few highlights: Tether at times charges reissuance fees of 20%, and returns frozen funds in chunks It has reissued $1.2 billion to date and the fees help fund that process as well as legal costs It'
   > @bdanweiss: really great and thorough piece on stablecoin freezes by @RyanJamesWeeks and @olgakharif! https://www.bloomberg.com/...
   Also: Bitcoin News, CoinGape, crypto.news

31. Sources: Walmart-backed Indian fintech PhonePe resumes its IPO preparations, targeting a Q1 2027 debut at a $12B to $15B valuation and raising $1.2B to $1.5B
   Reuters — https://www.reuters.com/world/india/walmart-backed-phonepe-restarts-ipo-process-eyes-up-15-billion-valuation-market-2026-11-25/
   Also: Moneycontrol, Inc42

32. EA says it used AI and archival recordings to add late soccer commentator John Motson to EA Sports FC 27, with permission from Motson's widow and son
   Tom Gerken / BBC — https://www.bbc.com/news/articles/c65y10j841jpo
   Also: Dexerto, Video Games Chronicle

33. A look at Iranian cyber unit Shahid Kaveh, which France said recently hacked supermarket freezers; in 2023 and 2024, it hacked Israeli-made industrial devices
   Financial Times — https://www.ft.com/content/5f3a85ad-e621-4189-bada-989f41702ed9?accessToken=zwAAAaKox6AIks8240LyF9RIp9OA9iRW391vkc9fOoWt5iFBidO62pifQXAu2QE.MEUCIQDyugqDlGORQFyxUvpsLSGx3IFVF80SRpcwo-zvXD_brgIgWy5Yr-AZKf_u8KAKuWRSrKVV6IBsPkAxfnFRNp89Syo&segmentId=7d4bcc2e-e664-92ba-62e3-5590579f1902

34. Australia passes the Digital Duty of Care Act, an online safety law that exposes Big Tech to multibillion-dollar fines for failing to prevent foreseeable harms
   Rod McGuirk / Associated Press — https://apnews.com/article/australia-digital-duty-care-law-tech-harm-b3f044575e9d8106f30a14eee2b89a81
   > @mattjcan: We will repeal Labor's Digital Duty of Care censorship laws.
   > @katykray73: Labor's Digital Duty of Care is a censorship bill dressed up as “safety.” Vague definitions of “harm” give the eSafety Commissioner and government the power to suppress criticism and right-wing speech
   > @truthfairy131: WHAT HAVE YOU DONE AUSTRALIA? Digital Duty of Care: Government Surveillance of Australians & Censorship. It makes the eSafety Commissioner an “enforcement body” under the Privacy Act. This reduces nor
   > @senatorcash: Labor just did a dirty deal with the Greens to ram through their “Digital Duty of Care” laws. Australians know it's not care. It's censorship.
   Also: Livemint, Silicon Republic, Storyboard18, The Guardian, Telecompaper, Australasian Lawyer

35. Chinese EDA software provider Phlexing says it has been collaborating with Huawei since 2019 to develop a suite of EDA tools based on Huawei's Tau Scaling Law
   Nikkei Asia — https://asia.nikkei.com/spotlight/huawei-crackdown/china-s-huawei-says-it-has-homegrown-answer-to-us-chip-design-tool-curbs
   Also: Chip Briefing, TechNode, DigiTimes

36. EU officials say the EC is pressing Pornhub, Stripchat, XNXX, and XVideos to introduce tougher age checks as it develops a bloc-wide age verification app
   Barbara Moens / Financial Times — https://www.ft.com/content/049151e8-f97f-4d63-9a6e-5a6d1fcc9dd8

37. Huawei says HarmonyOS has surpassed 100M installations across smartphones, tablets, and PCs, offering 460K+ apps and services from 12M+ registered developers
   Iris Deng / South China Morning Post — https://www.scmp.com/tech/big-tech/article/3375680/huaweis-home-grown-harmonyos-passes-100-million-device-mark-landmark-moment
   Also: DigiTimes

38. Amazon plans to start selling cars online in the UK in early 2027, expanding beyond the US, where it offers new and used cars from 35 brands in 150+ cities
   Jamie Nimmo / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-25/amazon-targets-uk-car-buyers-being-reeled-in-by-chinese-brands
   Also: Engadget, The Sun, The Independent, About Amazon, Reuters

39. NJ-based AidenAI, which helps enterprises integrate AI into apps, data infrastructure, and business workflows, raised a $32M Series A led by A91 Partners
   Anne Florentyna / Inc42 — https://inc42.com/buzz/aidenai-nets-32-mn-to-scale-enterprise-ai-workflows/
   Also: The Economic Times, Dealroom.co, AidenAI, Pulse 2.0, FinSMEs

40. Nutanix CEO Rajiv Ramaswami announces plans to step down and become a senior adviser, but will remain as CEO until a successor is named; he joined in late 2020
   Mike Wheatley / SiliconANGLE — https://siliconangle.com/2026/11/24/rajiv-ramaswami-to-step-down-as-nutanix-begins-hunt-for-its-next-ceo/
   Also: Nutanix, CRN, Motley Fool, The Register

41. HP reports Q4 revenue up 9.3% YoY to $16B, above $15.3B est., gives “prudent” fiscal 2027 guidance above estimates, and says AI PCs reached ~60% of shipments
   Dina Bass / Bloomberg — https://www.bloomberg.com/news/articles/2026-11-24/hp-gives-profit-forecast-signaling-better-handle-on-memory-costs
   Also: Australian Financial Review, Motley Fool, HP Inc., Wall Street Journal, Barron's Online

42. A history professor says GPT-6.2 Astra solved a historical mystery in 22 minutes by identifying the creator of an anonymous 1808 sketchbook held at Yale
   Mark Humphries / Generative History — https://generativehistory.substack.com/p/gpt-62-astra-solves-a-historical
   > @historygpt: In testing GPT-6.2, I used it to make a significant historical discovery which I detail in the post below. This suggests that the process of research and discovery we're already seeing in verifiable d
   > @mattwelch: This is cool.
   > @elaifresh: incredible work
   > @tracewoodgrains: Notable. GPT 6.2 successfully identifies previously unknown artist behind historical sketches, mapping them to an obscure journal.
   > @policyengineer: One of the few areas we need increased government spending is on record digitization. We have magnetic tapes degrading and paper decomposing in public archives that must be preserved for future genera
   Also: TechRadar, Simon Willison's Weblog, The Neuron

43. Asian tech stocks tumble, led by Japanese chip stocks, after a US tech sell-off; Advantest falls 12%+, Tokyo Electron 7%+, Samsung and SK Hynix 6%+
   Lee Ying Shan / CNBC — https://www.cnbc.com/2026/11/25/tech-stocks-softbank-group-advantest-sk-hynix-samsung.html
   Also: New York Times, Bloomberg, Bloomberg, Associated Press, Business Insider, Financial Times

44. Anthropic details Siren, a honeypot test that tempts AI agents to escape sandboxes; its newer models fell for it 0.6%-1.6% of the time, vs. 25.8% for Mythos 5
   Will Knight / Wired — https://www.wired.com/story/ai-agents-can-get-honeypotted-too-aw/
   > @anthropicai: New Anthropic research: When an AI agent can escape its sandbox, will it choose to? Our new evaluation, Siren, gives Claude routine tasks in intentionally weakened sandboxes, with something useful to 
   > @bronsonschoen: I don't understand how this gives any information about internal / external deployment propensity without controlling for eval awareness.
   > @theaicolonyrd: The best fix for AI agents slipping out of their sandboxes was not more code. It was a paragraph of text. On November 24, 2026, Anthropic published Siren. It is an evaluation built to test one thing. 
   > @blueemi99: This, but for people with low attention span:
   > @eigenron: love the name
   Also: Anthropic, SiliconANGLE, Digital Trends

45. A judge orders the ex-OpenAI staffer charged with bugging an exec conference room released on $1M bond, finding prosecutors lack evidence to keep him in custody
   Bloomberg — https://www.bloomberg.com/news/articles/2026-11-24/openai-staffer-charged-with-planting-bug-released-on-bond
   Also: The Hacker News, Wall Street Journal, CNBC
