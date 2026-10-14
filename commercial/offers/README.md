# Offers

An **offer** is how a product is sold: price, billing model, access period, renewal, and the refund, cancellation and payment-failure terms that apply. Products (`products/`) say *what* a customer gets; offers say *on which terms*. One product can have several offers, such as monthly, annual and a 3-month pass.

**Decided by the owner on 2026-09-30.** No paid offer is on sale yet. Before one goes on sale, the refund and cancellation terms need a legal review for the jurisdictions sold into (see `../billing/refund-policy.md`). Prices are not published on the website until they are on sale (commercial principles: every public statement must be true on the day it is published).

| Offer | Product | Price | Billing | Audience | Status |
|---|---|---|---|---|---|
| `community` | Community | €0 | Free | Everyone | available |
| `professional-monthly` | Professional | €29 / month | Recurring | Individual professionals | planned |
| `professional-pass-3m` | Professional | €79 | One-time, 3 months | Evaluation and short-term use | planned |
| `professional-annual` | Professional | €290 / year | Recurring | Individual professionals | planned |
| `architect-monthly` | Architect | €79 / month | Recurring | Experienced architects | planned |
| `architect-pass-3m` | Architect | €199 | One-time, 3 months | Evaluation and short-term use | planned |
| `architect-annual` | Architect | €790 / year | Recurring | Experienced architects | planned |
| `team` | Team | from €750 / month | Recurring | Architecture and data teams | future |
| `enterprise` | Enterprise | from €25,000 / year | Contract | Organisations | future |
| `platform` | Platform | from €75,000 / year | Contract | Organisations adopting architecture-as-code | future |

## Fields

| Field | Values |
|---|---|
| `id` | `offer-<file name>`. Immutable once sold. |
| `product` | A product in `products/`. |
| `status` | `available`, `planned` or `future`. Never more available than the product. |
| `owner` | `user` or `organization`: who holds the resulting access. |
| `billing.model` | `free`, `recurring`, `one_time` or `contract`. |
| `billing.interval` | `month` or `year`, for recurring offers only. |
| `billing.amount`, `billing.currency` | Major units, for example `29` and `EUR`. With `amount_is_minimum: true` the price is "from". |
| `access.duration` | `billing_period` (recurring), `3_months` and similar (one-time), `1_year` (contract), `unlimited` (free). |
| `renewal.automatic` | `true` only for recurring offers. |
| `payment_failure` | `grace_days` and `retry_days`, for recurring offers ([payment failure policy](../billing/payment-failure-policy.md)). |
| `refund` | `eligible_days`, `condition` and `on_full_refund` (`end_access` or `keep_access`), or `terms: contract` ([refund policy](../billing/refund-policy.md)). |
| `cancellation.effective` | `end_of_period`, `contract` or `not_applicable` ([cancellation policy](../billing/cancellation-policy.md)). |
| `decided` | Date of the owner's decision. |

`dakb.py validate` checks every offer (rule E112): references, allowed values, consistency with the billing policy, and that every product has an offer.

No payment platform reads these files today (`00-system/governance/organisation-structure.md`). A future platform reads them at deployment; the payment provider then holds the actual prices, and they must match `billing.amount`.
