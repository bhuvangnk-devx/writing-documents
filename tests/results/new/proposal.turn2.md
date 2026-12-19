I wrote the proposal to `/tmp/wd-eval2/out/new/proposal.md`.

- **For and action:** The proposal is for Mei Lin, who decides, and the CTO, who checks the method. Mei Lin must sign by 20 January so work starts in the first week of February.
- **Depth:** Layered. Page 1 is the executive summary, and the CTO's method detail is labelled "technical detail".
- **Mindset I assumed:**
  - Mei Lin cares about cost, risk and the date. She would say no if the 60% saving looks firm when it is not.
  - The CTO doubts accuracy claims from a test on historical data. So the limit sits in the executive summary, the proof of concept section, the risks and the pricing section.
- **Length:** 690 words in total, with 140 on page 1. That is under the 1,200 and 400 limits and shorter than the source.
- **Checks:**
  - `doc_check` found no problems. It flagged only "SGD", which I left because it is a currency code.
  - All sums are correct: 52,000 + 48,000 + 48,000 = 148,000.
  - I did not run the fresh-model summary test. I only generated its prompt. Run `summary_test.py prompt` on the file if you want it done.
- **What I chose:**
  - I did not add the derived workload figure of about 1,650 staff hours a month. The source does not state it, and you did not ask for it.
  - I wrote "This proposal covers these three document types only" as the scope limit. The source gives no exclusions.
  - In Risks I wrote that Phase 3 shows Lumen live results before cutover. This follows from the parallel run, but the source does not say it.
- **Questions the document does not answer:**
  - Security and data handling.
  - Support and warranty.
  - Payment milestones and how long the price is valid.
  - The team and past projects.
  - The CTO will probably ask about these. The source has no facts for them, so I left them out.
- **Check before you send:**
  - The SGD 38,000 loss is credited to Mei Lin. Confirm she is happy to see it quoted.
  - The "Name the operations lead, before week 1" date is my proposal, not from the source.
  - Add the missing items above, or tell Lumen they come later.

**Cover message:**
```
Hi Mei Lin, attached is our proposal for the document processing pipeline: SGD 148,000, 12 weeks. To start in the first week of February, we need your signed agreement by 20 January. Page 1 has the summary and the ask. The "Proposed solution" section is for your CTO.
```

I can add a 2-3 line summary block on top, or expand to full depth with security and support sections once you have the facts.
