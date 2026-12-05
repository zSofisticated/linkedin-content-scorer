
# LinkedIn Content Scorer

**Companion repo:** [positioning-messaging-gem](https://github.com/zSofisticated/positioning-messaging-gem) — score message match against the stress-tested positioning statement before scoring the post on its own merits.

Score a draft LinkedIn post the way a senior B2B growth marketer would —
hook strength, scroll-stop factor, CTA clarity, proof-point strength,
jargon, and structure — before you hit publish, not after.

Three ways to use it, same scoring logic underneath:

| Version | What it is | Setup |
|---|---|---|
| [`/prompts`](./prompts/linkedin_content_scorer.md) | A single copy/paste prompt | None — paste into Claude or ChatGPT |
| [`/cli`](./cli/score.py) | A Python CLI using the Claude API | `pip install -r cli/requirements.txt` |
| [`/web`](./web/index.html) | A single-file browser demo | Open `index.html`, paste your own API key |

---

## Why this exists

I write and score B2B content daily as part of running partner and
demand-generation programs for premium and technology brands — and I built
this repo to make that scoring process explicit, repeatable, and something
anyone can run against their own drafts, not just something I do by feel.

It's a small tool on purpose. The value isn't the code — it's the scoring
framework underneath it, which comes out of running content and partner
programs where the actual output was measured: brand search spikes,
lead-form completion, pipeline growth. This is that same instinct for
"what actually moves the needle" applied to a single LinkedIn post before
it goes out.

## What it scores

1. **Hook Strength** — does the first 1–2 lines earn the "see more" click?
2. **Scroll-Stop Factor** — does it pattern-interrupt a feed, or blend in?
3. **CTA Clarity** — one clear next step, or none at all?
4. **Proof-Point Strength** — specific numbers and outcomes, or vague claims?
5. **Jargon & Clarity** — plain language, or corporate speak?
6. **Structure & Readability** — mobile-skimmable, or a wall of text?

See [`/examples/before_after_example.md`](./examples/before_after_example.md)
for a worked example — a generic "proud to announce" post scored at 17/60,
rewritten to 53/60 using the same underlying facts.

## Quick start (CLI)

```bash
git clone https://github.com/zSofisticated/linkedin-content-scorer.git
cd linkedin-content-scorer/cli
pip install -r requirements.txt
export ANTHROPIC_API_KEY="your-key-here"

python score.py "Excited to announce our Q3 results..."
# or
python score.py --file draft.txt
```

## Quick start (web)

**Live demo:** [zsofisticated.github.io/linkedin-content-scorer/web](https://zsofisticated.github.io/linkedin-content-scorer/web/)

Or open [`/web/index.html`](./web/index.html) directly in a browser — no
build step, no server. Paste your own Anthropic API key (kept in the
browser tab only, never stored or transmitted anywhere but Anthropic's API)
and your draft post.

## Quick start (prompt only)

No installs at all — open
[`/prompts/linkedin_content_scorer.md`](./prompts/linkedin_content_scorer.md),
copy the prompt block, and paste it into Claude or ChatGPT along with your
draft.

---

## About

**Zsofia Raffa** is a GTM and AI growth expert with 15+ years of B2B
marketing experience across EMEA, based in Frankfurt, Germany, working across demand generation, partner marketing,
programmatic advertising, and B2B channel strategy. Selected track record:

- **Tesla Energy (EMEA)** 
- **Mindshare / Lufthansa** — built a global programmatic advertising
  program across 35+ countries, generating 20% media savings in year one.
- **Kodak Alaris (EMEA)** — delivered consistent year-over-year pipeline
  growth.
- **ADLINK Technology** — managed a multi-million-euro pipeline through
  co-marketing with Intel, NVIDIA, and Arrow.

Also: AI Consultant & IT Project Manager certification (IU Akademie, 2026),
M.A. Economics (Corvinus University of Budapest), speaker at Martecopia
2024 (London), and author of the **zSofisticated** LinkedIn newsletter on
B2B marketing and sales.

**Say hello:** if you're applying this kind of systematic, measurable
approach to B2B content, partner programs, or demand-gen,
[connect on LinkedIn](https://www.linkedin.com/in/zsofia-raffa) or open an
issue here.

---

## Repo structure

```
linkedin-content-scorer/
├── prompts/
│ └── linkedin_content_scorer.md # copy/paste prompt, no install
├── cli/
│ ├── score.py # Python CLI, calls Claude API
│ └── requirements.txt
├── web/
│ └── index.html # single-file browser demo
├── examples/
│ └── before_after_example.md # worked before/after example
├── LICENSE
└── README.md
```


## Roadmap

- [ ] Batch scoring for a content calendar (CSV in, scored CSV out)
- [ ] Configurable scoring rubric (weight dimensions per audience/niche)
- [ ] Optional comparison mode: score two drafts side-by-side

Contributions and forks welcome — this is meant to be a working example,
not a finished product.

---
