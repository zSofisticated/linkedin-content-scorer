# Worked example: 17/60 → 53/60

A typical company announcement post, scored with [`/prompts/linkedin_content_scorer.md`](../prompts/linkedin_content_scorer.md), then rewritten using **the same underlying facts**. Nothing new was invented — the rewrite only changes which facts lead and how they are packaged.

The company and numbers are fictional.

---

## Before

> We are proud to announce that Northfield Systems has been named a Gold Partner for 2026! 🎉🎉
>
> This is a testament to the hard work and dedication of our amazing team and our commitment to delivering best-in-class solutions that drive real value for our customers. Over the past year we have leveraged synergies across our ecosystem to achieve significant growth and help our customers on their digital transformation journey.
>
> Thank you to our partners and customers for your continued trust and support. We look forward to an exciting 2026!
>
> Learn more on our website, follow our page, and contact us to find out how we can help!
>
> #partnership #gold #digitaltransformation #innovation #growth #team #success #b2b #technology #proud

**Audience assumed:** operations and IT leaders at mid-sized manufacturers (the company's buyers)
**Background facts the author gave the scorer, but left out of the post:**
- Customers went live in 5 months on average in 2025, across 14 projects; the industry average is 9 months.
- What drives it: a fixed 2-week scoping phase, one named lead per project, weekly demos.
- A scoping checklist the team already uses.

## Score: 17/60 — Start again from the core point

| Dimension | Score | Why |
|---|---|---|
| Hook strength | 2/10 | "We are proud to announce" is the most common opener on LinkedIn. It tells a buyer nothing about why they should care. |
| Scroll-stop factor | 2/10 | Every partner posts the same badge announcement in the same week. Nothing here is different. |
| CTA clarity | 3/10 | Three competing asks: "learn more", "follow", "contact us". The reader takes none. |
| Proof-point strength | 2/10 | "Significant growth" and "real value" with no numbers — while a strong number (9 → 5 months) exists and is left out. |
| Jargon & clarity | 3/10 | "Best-in-class", "leveraged synergies", "digital transformation journey". |
| Structure & readability | 5/10 | Short enough, but the middle paragraph is a dense block and 10 hashtags clutter the end. |

### Top 3 fixes
1. Lead with the customer outcome (go-live in 5 months instead of 9), not the badge.
2. Replace the three CTAs with one.
3. Cut the jargon and nine of the ten hashtags.

---

## After

> Our customers went live in 5 months last year. The industry average is 9.
>
> That's across 14 projects in 2025 — and it's the main reason we were just named a Gold Partner for 2026.
>
> What made the difference:
> → A fixed 2-week scoping phase before any build starts
> → One named lead per project, from kickoff to go-live
> → Weekly demos instead of a big reveal at the end
>
> None of this is complicated. Most delays come from skipping the scoping phase.
>
> If your project is stuck past month 6, comment "scope" and I'll send you the checklist we use.
>
> #manufacturing #ERP

## Score: 53/60 — Publish

| Dimension | Score | Why |
|---|---|---|
| Hook strength | 9/10 | A specific number with a built-in contrast ("5 months … average is 9") before the "see more" cut. |
| Scroll-stop factor | 8/10 | Reads as a lesson, not a badge announcement — stands out in the week every partner posts their badge. |
| CTA clarity | 9/10 | One step, low effort, with a clear reward ("comment 'scope'"). |
| Proof-point strength | 9/10 | 5 vs 9 months, 14 projects, a named year. The badge becomes supporting proof, not the headline. |
| Jargon & clarity | 9/10 | Plain words a plant manager reads in one pass. |
| Structure & readability | 9/10 | Short lines, arrows for the three reasons, two relevant hashtags. |

> **Note:** every fact in the rewrite came from the author. When a fact is missing, the scorer leaves an `[ADD: ...]` placeholder instead of inventing one — never publish invented proof.
