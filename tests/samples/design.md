# Design Document: Caching Layer for the Briefing Service

## 1. Overview

This document describes the proposed design for introducing a caching layer into the Briefing Service. The Briefing Service is responsible for generating the pre-meeting briefings that relationship managers use. It is a Python FastAPI service that calls the data warehouse for customer data and then calls an LLM to generate the briefing text. This document will go through the background, the requirements, the options we considered, the proposed design, and the risks.

## 2. Background

Over the last month, we have observed that the Briefing Service has experienced increasing latency and cost. The p95 latency of a briefing request is currently 14.2 seconds, and our LLM spend in November was USD 1,850 against a budget of USD 1,200. Analysis of the request logs shows that 38% of briefing requests are for a customer who already had a briefing generated in the previous 24 hours, and the underlying data had not changed in 91% of those cases. This suggests there is a significant opportunity for caching.

## 3. Requirements

The caching layer should reduce latency and cost while ensuring that RMs never see stale data. Specifically, a cached briefing must be invalidated when the customer's holdings or transactions change. The solution should also not require any changes to the data warehouse, as the data warehouse team has said they cannot take on new work before March.

## 4. Options Considered

We looked at three options. Option A is an in-memory cache in each service instance. This is simple but the service runs on 4 instances, so the hit rate would be lower and memory would be duplicated. Option B is a shared Redis cache keyed on customer ID plus a hash of the input data. This gives a shared hit rate and handles invalidation naturally because any change in the input data changes the hash. Option C is to precompute briefings overnight for all customers with meetings the next day. This could give the best latency, but meeting calendars are only 60% complete in the CRM, so it would miss many requests, and it would generate briefings that are never used.

## 5. Proposed Design

We propose Option B. On each request, the service fetches the customer data from the warehouse as it does today (this takes about 1.1 seconds), computes a SHA-256 hash of the normalized input, and looks up the key customer_id:hash in Redis. On a hit, it returns the cached briefing. On a miss, it calls the LLM, stores the result with a TTL of 24 hours, and returns it. Because the key includes the hash of the input data, stale data cannot be served. We estimate the hit rate at about 35% (38% repeat requests times 91% unchanged data). Based on that, LLM cost would fall by about 35% to roughly USD 1,200 per month, and p95 latency for cache hits would be about 1.3 seconds. Misses keep the current latency. We will use the existing Redis cluster that the notifications team runs, which has spare capacity; we need their approval, and Wei from that team has said informally that it should be fine.

## 6. Risks

There is a risk that the hit rate is lower than estimated if RMs' usage patterns change. There is also a risk around the shared Redis cluster: if the notifications team needs the capacity, we may need our own cluster, which would cost about USD 180 per month. Prompt changes would also invalidate the cache, which is acceptable. Finally, the cached briefings contain customer financial data, so the Redis cluster must meet the bank's data-at-rest encryption standard; we have not yet confirmed this with the security team.

## 7. Next Steps

We would like reviewers to approve Option B. We also need the security team to confirm whether the shared Redis cluster meets the encryption standard, and the notifications team to formally approve use of their cluster. We aim to start implementation on 6 January.
