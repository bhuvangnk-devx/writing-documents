# Before and after: one status update

Same source content, three versions. Read the first screen of each and ask: what must Pak Hendra do, and by when?

| Version | Words | Where the ask is |
|---|---|---|
| A. Source, no skill | 636 | Second-to-last paragraph, as "we would really appreciate it". No date. |
| B. Old skill (main, 60d8092) | 327 | Line 1, then repeated in a table |
| C. New skill (this branch) | 204 | Opening paragraph, in bold |

AI summary test (a fresh model summarizes, a judge checks 7 must-keep facts, 2 runs each):

| Version | "What was this doc about?" | "3 bullets" |
|---|---|---|
| A. Source | 13 of 14 kept. One 3-bullet run said "Phase 2 is on track". The doc says it is at risk. | 5 of 7 kept in the run that did not contradict the doc |
| B. Old skill | 11 of 14 kept | 9 of 14 kept |
| C. New skill | 14 of 14 kept | 10 of 14 kept |

No summary block was added on top of C. The skill offered one in its reply, because the owner decided that it is optional.

---

## A. Source, no skill

# Weekly Project Update – Week 14

Hi team,

I hope everyone had a great week! As we continue our journey on the Northwind Bank RM Assistant engagement, I wanted to take a moment to share a comprehensive overview of where things stand across the various workstreams, along with some reflections on the progress we have made and the road ahead.

## Background

As you may recall, the RM Assistant project kicked off in early September with the goal of helping relationship managers prepare for client meetings more efficiently by pulling together portfolio data, recent transactions, and product recommendations into a single briefing. The project is structured into three phases, and we are currently in Phase 2, which focuses on integrating with the core banking data warehouse and expanding the pilot to more users.

## Progress This Week

The team has been working very hard this week and I am pleased to report that we made significant progress on a number of fronts. On the data integration side, the engineering team completed the connection to the portfolio holdings tables in the data warehouse, and we are now able to pull holdings for all 4,200 pilot customers. The transactions feed is also mostly working, although there are still some issues with the way certain foreign currency transactions are being represented, which the team is looking into.

On the pilot side, we onboarded 18 additional relationship managers from the Jakarta Selatan branch, bringing the total number of pilot users to 43. Feedback has been generally positive, with RMs telling us that the briefings save them time. In the survey we ran last Friday, the average reported time to prepare for a client meeting dropped from 35 minutes to 12 minutes, which is a really encouraging result, although we should note that only 21 of the 43 RMs responded to the survey so far.

We also had a productive session with the compliance team regarding the product recommendation feature. They raised some concerns about whether the recommendations could be considered financial advice under the OJK guidelines, and it was agreed that we would add a disclaimer and that the recommendations would need to be reviewed by Ibu Ratna's team before they are shown to RMs in production.

## Challenges and Risks

As with any project of this complexity, there have been some challenges along the way. The biggest issue at the moment is that the service account we need to access the production data warehouse has still not been created. This has been pending for some time now, and it is currently waiting on a design review from Reza on the infrastructure team. Without this service account, we cannot move the pilot onto production data, and the Phase 2 go-live date of 15 January could be at risk if the account is not created by 23 December, because the team needs about three weeks of testing on production data before go-live.

Another smaller point is that the LLM costs have been somewhat higher than we originally estimated, at roughly USD 1,850 for November versus the USD 1,200 we had budgeted, mostly because of longer briefings. We are looking at some options to bring this down, such as caching and shorter prompts, and we think we can get back within budget by January.

## Next Steps

Going forward, the team will continue working on the foreign currency transaction issue, will follow up on the service account, and will start preparing the compliance disclaimer text. We would also really appreciate it if Pak Hendra could help us escalate the service account request with Reza's manager, as this is now the critical path item. We will also share the updated cost projections next week.

Thank you all for your continued support, and please don't hesitate to reach out if you have any questions or concerns!

Best regards,
Arjun


---

## B. Old skill (main)

# RM Assistant, Week 14: Phase 2 go-live on 15 January is at risk

**Pak Hendra, we need your help by 23 December.** The service account for the production data warehouse is not created yet. It waits for a design review by Reza (infrastructure team). The team needs about three weeks of testing on production data before go-live. If the account does not exist by 23 December, the 15 January go-live date is at risk. Please ask Reza's manager to speed up the review. Other work continues. One smaller issue: the cost of the AI language model (LLM) was USD 1,850 in November against a budget of USD 1,200.

## What we need from you

| Request | By |
|---|---|
| Escalate the service account request to Reza's manager | 23 December |

## Progress this week

| Area | Result |
|---|---|
| Pilot users | 43 relationship managers (RMs), up by 18 from the Jakarta Selatan branch |
| Meeting preparation time | Average fell from 35 to 12 minutes (survey: 21 of 43 RMs answered) |
| Holdings data | Connected for all 4,200 pilot customers |
| Transactions data | Mostly working. Some foreign currency transactions show wrongly. The team is fixing this. |
| Compliance | Agreed: add a disclaimer, and Ibu Ratna's team reviews recommendations before RMs see them in production |

Only about half of the pilot users answered the survey. Treat the 12-minute figure as early.

## Risks

**Service account (critical path).** Without it, the pilot cannot move to production data. This is the only item that can move the go-live date.

**LLM cost.** November cost was USD 1,850, which is USD 650 over budget. Briefings are longer than we planned. We will try caching and shorter prompts. We expect to be back within budget by January. This is an estimate, not a result. We will send updated cost projections next week.

## Next steps for the project team

1. Fix the foreign currency transaction display.
2. Follow up on the service account with Reza.
3. Write the compliance disclaimer text.
4. Share updated cost projections next week.

Arjun


---

## C. New skill (this branch)

# RM Assistant, Phase 2: Week 14 update

**To:** Pak Hendra and the project team. **From:** Arjun.

**At risk:** the Phase 2 go-live on 15 January is at risk. The production service account is not created. It waits on a design review by Reza (infrastructure team). **Ask: Pak Hendra, please escalate the service account request to Reza's manager so the account exists by 23 December.** The team needs three weeks of testing on production data before go-live.

## Done

- **Data:** the warehouse connection pulls holdings for all 4,200 pilot customers.
- **Pilot:** 18 more relationship managers (RMs) joined from Jakarta Selatan. The pilot has 43 RMs.
- **Time saved:** average meeting preparation fell from 35 to 12 minutes. Only 21 of 43 RMs answered the survey.
- **Compliance:** recommendations need a disclaimer. Ibu Ratna's team must review them before RMs see them in production.

## Open

- **Foreign currency transactions:** the feed shows some of them wrongly. The team is fixing this.
- **Language model (LLM) cost:** November cost USD 1,850 against a USD 1,200 budget, because briefings are longer. Caching and shorter prompts should fix this by January. Not yet tested.

## Next

- The team writes the disclaimer text and fixes the foreign currency feed.
- Arjun shares updated cost projections next week.
