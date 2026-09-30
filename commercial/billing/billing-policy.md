# Billing policy

**Decided by the owner on 2026-09-30.** It applies to the offers in `../offers/`. It needs a legal review before the first paid offer goes on sale (see [refund policy](refund-policy.md#legal-review)).

## Principles

1. **The payment provider says whether money was paid; the platform decides what the customer may use.** Access comes from entitlements, not from payment status.
2. **Community always remains.** When paid access ends, the customer keeps Community access, their account and their work. Nothing is deleted because a payment stopped.
3. **Cancellation, refund and payment failure are separate events** with separate rules:

| Event | What happens to money | What happens to access | Policy |
|---|---|---|---|
| Cancellation | Future renewals stop | Access continues until the end of the paid period | [Cancellation](cancellation-policy.md) |
| Refund | Money is returned | The entitlement rule of the offer applies (`on_full_refund`) | [Refund](refund-policy.md) |
| Payment failure | Payment is retried | Access continues through the grace period, then paid access ends | [Payment failure](payment-failure-policy.md) |

**Cancelled does not mean revoked.** For example, a Professional customer cancels on 10 October after paying for October. They keep Professional access until the end of October, and it does not renew.

## Billing models

| Model | Offers | Renewal | Access |
|---|---|---|---|
| Free | Community | none | Unlimited |
| Recurring | Professional and Architect monthly or annual; Team | Automatic | For each paid billing period |
| One-time | 3-month passes | none | From payment until the end of the term; then back to Community |
| Contract | Enterprise, Platform | Per contract | Per contract |

## Enterprise and Platform

Terms, including refunds, cancellation, payment and renewal, are set in the commercial agreement, not by these consumer billing rules.

## Open points (owner)

- Whether prices include VAT, and tax handling (for example Stripe Tax) before sale.
- Team: seat or usage basis behind "from €750 / month".
- Whether a pass and a subscription for the same product may overlap (the platform allows it: access lasts while either is valid).
