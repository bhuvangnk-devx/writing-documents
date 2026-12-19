**Who it is for:** Mei Lin (decides, holds budget) and Lumen's CTO (checks the approach). After reading, Mei Lin signs the agreement by 20 January. She also names an operations lead and provides a TMS sandbox.

**Outline: AI document processing proposal for Lumen Logistics** (proposal, layered depth, about 800 words)

1. **Executive summary**: Lumen loses about SGD 38,000 a quarter to document errors. We propose a 12-week build for SGD 148,000. Running cost is SGD 2,100 a month. We need a signed agreement by 20 January.
2. **Understanding of your need**: 9,000 documents a month, 14 data entry staff, 11 minutes per document, about 4% error rate, and SGD 38,000 in demurrage and penalties last quarter.
3. **Proposed solution**: the pipeline reads the document, checks the fields, and sends clean data to the TMS (transport management system) through its existing API. Low-confidence documents go to a human reviewer.
   - 3.1 How it works (technical detail, for the CTO): OCR, a large language model for field extraction, rule-based validation, TMS API push, review screen.
   - 3.2 Evidence from the proof of concept: 600 historical documents, 96.5% field-level accuracy, 71% passed with no human review.
   - 3.3 Limit: the test used historical documents only. Accuracy on live documents, especially handwritten customs forms, may differ.
4. **Scope and phases**: what each of the three phases covers, and what is out of scope.
   - Phase 1, weeks 1–4: bills of lading and commercial invoices.
   - Phase 2, weeks 5–8: customs declarations and the review screen.
   - Phase 3, weeks 9–12: parallel run, then cutover.
5. **Pricing**: a table with Phase 1 at SGD 52,000, Phase 2 at SGD 48,000, Phase 3 at SGD 48,000, total SGD 148,000, and running cost. It also states the expected 60% cut in manual entry effort and that it depends on the live straight-through rate.
6. **Dependencies and assumptions**: a TMS API sandbox by the start of week 1, and a named operations lead to sign off each phase.
7. **Next steps**: Lumen signs by 20 January so work starts in the first week of February. Lumen names the operations lead. Lumen provides the sandbox.

I would cut the "Introduction" and "Why devx" sections. They hold praise and no facts. "About devx" would shrink to one line, or go if you add no named projects.

**What I assumed about the readers:**
- Mei Lin cares about cost, risk and payback. She says no if the 60% saving looks unproven.
- The CTO doubts AI accuracy claims. The CTO needs the method, the test setup and the limit.

**Gaps in the source:**
- It has no team section, security or data handling, support or warranty, payment terms, or proposal validity. I will not invent them. Tell me if you want to supply them.
- It does not state the payback period. I will not calculate one.

Is this good enough for you?
