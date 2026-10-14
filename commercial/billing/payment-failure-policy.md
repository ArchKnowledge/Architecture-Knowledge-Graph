# Payment failure policy

**Decided by the owner on 2026-09-30.** It applies to recurring offers (`payment_failure` in each offer).

A failed renewal must not lock a customer out at once: cards expire and banks reject payments temporarily. Failed payments get a **14-day grace period**, during which paid access continues.

```text
Payment due
   -> payment fails            day 0   notify the customer; paid access continues
   -> retry                    day 3
   -> retry + warning          day 7
   -> final attempt            day 14
   -> still unpaid             subscription cancelled; paid access ends; Community remains
```

| | During the grace period (days 0–14) | After the final failed attempt |
|---|---|---|
| Paid capabilities | Active | Ended |
| Community access | Active | Active |
| Account, work, organization | Kept | Kept, nothing deleted |
| Subscription | Past due; Stripe retries | Cancelled; the customer can subscribe again |
| Successful retry | Access continues; the new period starts | — |

## Implementation (when a payment platform is built)

No payment platform exists today (`00-system/governance/organisation-structure.md`). When one is built:


- In Stripe, set the retry schedule to days 3, 7 and 14, and choose *cancel the subscription* when all retries fail. Turn on e-mails for failed payments and expiring cards.
- The platform should keep a `past_due` subscription's entitlement valid until `current_period_end + grace_days`. The time window decides access, so the grace period ends even if no webhook arrives.
