# Northwind Bank RM Assistant, Week 14: Phase 2 go-live on 15 January is at risk

**To:** Pak Hendra and the Northwind Bank project team
**From:** Arjun

**Status: at risk.** The production service account is not created. It waits on Reza's infrastructure design review. The team needs three weeks of testing on production data before go-live. If the account does not exist by 23 December, the 15 January go-live date is at risk.

**Ask:** Pak Hendra, please escalate the service account request to Reza's manager. We need the account by 23 December.

## Progress: pilot grows to 43 RMs, time saved
- **Data:** We pull portfolio holdings for all 4,200 pilot customers.
- **Pilot:** 18 new relationship managers (RMs, who use the assistant) from Jakarta Selatan joined. The pilot now has 43 RMs.
- **Time saved:** In the survey, average meeting preparation fell from 35 to 12 minutes. Only 21 of 43 RMs have answered.
- **Compliance:** Ibu Ratna's team will review product recommendations before RMs see them in production. We add a disclaimer, because the regulator OJK may treat recommendations as financial advice.

## Risks: foreign currency data and LLM cost
- **Foreign currency transactions:** The transactions feed shows some of them wrongly. The team is fixing it.
- **Cost of the large language model (LLM):** November cost USD 1,850 against a budget of USD 1,200. We will use caching and shorter prompts to return to budget by January.

## Next
- **Arjun's team:** Fix the foreign currency issue and write the disclaimer text.
- **Arjun:** Send updated cost projections next week.
