# Brief: 3-year monthly model of a consulting practice

This practice is made up. Every figure in this brief is invented for the example and is not data from any real business.

A solo-led consulting practice gets clients from its website (free resources capture leads) and from referrals. Build a month-by-month Monte Carlo model for months 1 to 36 and answer the questions at the end.

## Uncertain inputs (drawn once per trial, constant across the 36 months)

Ranges are 90% intervals (5th to 95th percentile). All are log-normal except visit growth, which is normal.

| Input | 5th pct | 95th pct |
|---|---|---|
| Website visits in month 1 (`v0`) | 6,000 | 11,000 |
| Monthly visit growth rate (`g`, normal) | -0.5% | +3.0% |
| Visit to lead rate (`lead_rate`) | 1.5% | 4.0% |
| Lead to sales call rate (`call_rate`) | 1.0% | 4.0% |
| Sales call to client rate (`close_rate`) | 10% | 30% |
| Monthly client churn (`churn`) | 6% | 15% |
| Referrals per active client per month (`ref_rate`) | 1% | 4% |
| Monthly retainer per client, USD (`retainer`) | 3,500 | 8,000 |
| Fixed costs per month, USD (`fixed`) | 22,000 | 30,000 |
| Delivery cost as share of revenue (`delivery_pct`) | 25% | 40% |

## Fixed values

- Clients at the start (month 0): 6. Cash at the start (month 0): USD 60,000.
- Marketing cost: USD 2,000 a month.
- Sales cycle: leads captured in month t become clients in month t+2.
- Payment terms: revenue earned in month t is collected in month t+1.

## Each month t = 1..36, in this order

1. `visits_t = v0 * (1+g)^(t-1) * noise_t`, where `noise_t` is log-normal with median 1 and log-sigma 0.10, drawn fresh every month.
2. `leads_t = visits_t * lead_rate`. For the two months before the model starts (months -1 and 0), use `leads = v0 * lead_rate` with no noise.
3. New web clients: `web_t ~ Poisson(leads_(t-2) * call_rate * close_rate)`.
4. Churned clients: `churned_t ~ Binomial(clients_(t-1), churn)`.
5. Referral clients: `ref_t ~ Poisson(clients_(t-1) * ref_rate)`. They sign in the same month.
6. `clients_t = clients_(t-1) - churned_t + web_t + ref_t`.
7. `revenue_t = clients_t * retainer`. Define `revenue_0 = 6 * retainer`.
8. `costs_t = fixed + delivery_pct * revenue_t + 2000`.
9. `cash_t = cash_(t-1) + revenue_(t-1) - costs_t`.

## Definitions

- **Cash-flow hole:** `cash_t < 0` in any month 1..36.
- **Bankrupt:** the first month `cash_t < -50,000` (the credit line is used up). For questions 4 and 6, keep simulating past bankruptcy and report over all trials.
- **Year-3 revenue:** sum of `revenue_t` for months 25..36.

## Questions

1. Probability of a cash-flow hole within 36 months.
2. Probability of going bankrupt by month 12, by month 24, and by month 36.
3. Probability that year-3 revenue is at least USD 600,000 and the practice never went bankrupt.
4. 10th, 50th and 90th percentile of: active clients at month 36, year-3 revenue, cash at month 36.
5. Among trials with a cash-flow hole, the median month in which it first happens.
6. Rank the ten uncertain inputs by their impact on cash at month 36. Report the top five in order.
7. What-if: the practice improves retention so churn is 4% to 10% instead of 6% to 15%. Re-answer questions 1, 2 (month 36 only) and 3.

Use enough trials that the probabilities are stable to about one percentage point.
