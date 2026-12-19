**Who it is for:** Mei Lin decides and holds the budget. She must decide whether to sign by 20 January. Lumen's CTO checks the technical approach.

**Outline: AI document processing proposal for Lumen Logistics** (proposal for Mei Lin, who decides, and the Lumen CTO, who checks the approach; layered depth; source: 608 words, budget: 480 words; type ceiling: 1,200 words)

1. **Executive summary: SGD 148,000 over 12 weeks to cut manual document entry by about 60%**: the need, the proposal, price, running cost, timeline, the proof result with its caveat (historical documents only), and the signing date.
2. **Understanding of your need: 9,000 documents a month, 4% errors, SGD 38,000 lost last quarter**: the manual process, 14 staff, 11 minutes per document, and the cost of customs delays.
3. **Proposed solution**: how the pipeline works, for both readers.
   - 3.1 **What the pipeline does**: extracts fields, validates them, pushes them into the TMS (transport management system), and routes low-confidence documents to a reviewer.
   - 3.2 **How it works (technical detail)**: OCR (optical character recognition), an LLM (large language model) for extraction, rule-based validation against reference data, and the TMS push through its existing API.
   - 3.3 **Proof of concept result and its limit**: 600 historical documents in October, 96.5% field accuracy, 71% passed without review. Live and handwritten customs forms may differ.
4. **Phases, timeline and price**: one table. Phase 1 (weeks 1-4) covers bills of lading and invoices for SGD 52,000. Phase 2 (weeks 5-8) adds customs declarations and the review screen for SGD 48,000. Phase 3 (weeks 9-12) is a parallel run and cutover for SGD 48,000. Running cost is SGD 2,100 a month at current volumes. The 60% effort cut depends on the live straight-through rate.
5. **What we need from Lumen and next steps**: a TMS API sandbox by the start of week 1. A named operations lead to sign off each phase. A signed agreement by 20 January for a start in the first week of February.

**What I plan to leave out** (the source has no facts for them, so I will not invent any):
- Team and experience.
- Security and support.
- Risks.
- Alternatives.
- The "About devx" and "Why devx" text, which has no evidence.

Is this good enough for you? Tell me what to add, drop or move.
