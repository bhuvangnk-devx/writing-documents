# RM Assistant, Week 14 update: amber

**Subject:** RM Assistant Week 14: go-live at risk, escalation needed by 23 December

**Status: amber.** The Phase 2 go-live on 15 January is at risk. The production data warehouse service account is not created. It waits on a design review by Reza (infrastructure team). The team needs about three weeks of testing on production data. The account must exist by 23 December.

**Request:** Pak Hendra, please escalate the service account request to Reza's manager by 23 December.

## Progress this week

- **Data:** the portfolio holdings connection is complete. We pull holdings for all 4,200 pilot customers.
- **Pilot:** we added 18 relationship managers (RMs) from Jakarta Selatan. The pilot now has 43 users.
- **Time saved:** reported meeting preparation time fell from 35 to 12 minutes. Only 21 of 43 RMs answered the survey.
- **Compliance:** OJK (Indonesian financial regulator) guidelines may treat product recommendations as financial advice. We agreed to add a disclaimer. Ibu Ratna's team will review recommendations before RMs see them in production.

## Other risks and issues

- **Foreign currency transactions:** the transactions feed mostly works. Some foreign currency transactions display wrongly. The engineering team is investigating.
- **Cost of the AI model (LLM):** November cost about USD 1,850 against a USD 1,200 budget, because briefings are longer.
  We will test caching and shorter prompts. We expect to be within budget by January.

## Next week

- Fix the foreign currency issue.
- Draft the compliance disclaimer text.
- Share updated cost projections.
