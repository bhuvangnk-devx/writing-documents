# RM Assistant, Week 14: amber, 15 January go-live at risk

**To:** Pak Hendra, Northwind Bank project team
**From:** Arjun
**Date:** 19 December 2026

**Status: amber.** The Phase 2 go-live on 15 January is at risk. The production data warehouse service account does not exist yet. It waits on a design review by Reza (infrastructure team). We need it by 23 December, because testing on production data takes about 3 weeks.

## Decisions and help needed

- **Pak Hendra:** escalate the service account request to Reza's manager by 23 December.
- **Ibu Ratna's team:** review product recommendations before relationship managers (RMs) see them in production. Review date to agree.

## Progress this week

- Holdings for all 4,200 pilot customers now load from the data warehouse.
- 18 RMs from Jakarta Selatan joined. The pilot has 43 RMs.
- Survey: average meeting preparation time fell from 35 to 12 minutes. Only 21 of 43 RMs answered.
- Compliance fears recommendations may count as financial advice under OJK (Indonesian financial regulator) guidelines. We will add a disclaimer.

## Risks and issues

- **Service account** (owner: Reza): see the top of this update.
- **Foreign currency transactions** show wrongly in the transactions feed. Engineering is fixing it. No fix date yet.
- **AI model cost:** USD 1,850 in November against a USD 1,200 budget, because briefings are longer. Caching and shorter prompts should bring it within budget by January.

## Next week

- Fix the foreign currency issue.
- Follow up on the service account.
- Draft the disclaimer text.
- Share updated cost projections.
