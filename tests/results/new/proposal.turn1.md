**Who it is for:** Mei Lin decides and holds the budget. Lumen's CTO checks the method. After reading, Mei Lin must sign the agreement by 20 January. Lumen must also give a TMS API sandbox by week 1 of the start and name an operations lead.

**Outline: AI document processing proposal for Lumen Logistics** (proposal, layered depth, about 900 words, within the 1,200-word limit)

1. **Executive summary**: the need (9,000 documents a month, 4% error rate, SGD 38,000 lost last quarter). The proposal (an AI pipeline). The price (SGD 148,000, 12 weeks). The main limit (the proof of concept used only historical documents).
2. **Understanding of your need**: the current process in Lumen's numbers: 14 staff, 11 minutes a document, about 4% errors, customs delays.
3. **Proposed solution** (for the CTO, labelled "technical detail"): how a document flows through the system.
   - 3.1 Approach and method: OCR, LLM field extraction, rule validation, TMS API push, human review for low confidence or a failed rule.
   - 3.2 Proof of concept result: 600 historical documents, 96.5% field accuracy, 71% passed with no human review. The limit is beside it: live and handwritten customs forms may differ.
4. **Scope and deliverables**: in scope are three document types, the review screen and the parallel run. The out-of-scope list is empty because your source gives none (see below).
5. **Plan and timeline**: a table of three phases with weeks and what each phase delivers.
6. **Pricing**: a table of SGD 52,000, 48,000 and 48,000 (total 148,000). Running cost is SGD 2,100 a month. The 60% effort cut is shown as an estimate that depends on the live straight-through rate.
7. **Assumptions and dependencies**: Lumen gives a TMS API sandbox by the start of week 1. Lumen names one operations lead to sign off each phase.
8. **Risks**: only the live accuracy risk and how the parallel run tests it.
9. **Next steps**: Mei Lin signs by 20 January for a start in the first week of February. Lumen gives the sandbox and the named lead.

**What I cut:** "Introduction", "About devx" and "Why devx". They give no facts a reader can use. Your source names no team, no past project and no results, so I add no "Team" section.

**Gaps the source does not fill:**
- No out-of-scope list, no security or data-handling detail, no support or warranty terms. The CTO may ask about these.
- No payment milestones or price validity date.
- No payback figure. I can compute the volume (9,000 documents × 11 minutes = about 1,650 staff hours a month). I would mark it as derived from your numbers. Tell me if you want it.

Is this good enough for you? Tell me what to add, drop or move, and I will draft after you confirm.
