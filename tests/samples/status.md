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
