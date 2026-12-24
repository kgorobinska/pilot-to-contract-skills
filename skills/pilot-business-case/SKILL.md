---
name: pilot-business-case
description: Builds a one-page business case for the budget holder from pilot results and the customer's own cost data, with low, base and high scenarios, payback, break-even and the maths shown. Use whenever a pilot is ending, someone asks "what's it worth?", a champion needs something for finance or a budget meeting, a pilot missed its target and still has to be defended, or a buyer wants ROI numbers before agreeing to a pilot. Not for the ROI of the user's own marketing, or for drafting contracts.
license: CC-BY-4.0
---

# Pilot business case

Turn what the pilot measured into money, on one page a CFO can check in five minutes.

*Pilot to Contract map, stage 08: prove value.*

## What good looks like

A CFO looks for the weak number first. A good page shows it before they find it, asks for a decision that fits the strength of the evidence, and survives being recalculated on the back of an envelope. The champion can forward it without editing the argument.

## Inputs

1. What the pilot measured, against which baseline, and the target if there was one
2. The customer's own figures: hourly cost, yearly volume, planned adoption
3. Rollout cost: yearly (licence, support) and one-off (implementation, training, the customer's internal time)

If the request has the pilot result and the volume, build the case now and label gaps as assumptions. Ask first, with at most three questions, only when one of those two is missing.

- **No pilot yet?** Don't predict savings, not even as "scenarios". Work out the break-even: the result a pilot must reach to cover the price. Run the script with `--break-even-only`, or use the break-even formula below, and show the saving needed at 100%, 75% and 50% adoption, and propose the 75% row as the pilot's target, "to confirm once we know the manual volume". Tell the user to check that the product can reach it before sending. Lead with a message the user can send. Round targets up, never down, so that meeting the target really covers the price. The message states what must be true for the price to pay off, without advising the buyer against it.
- **Given a finished case to check?** Recalculate it, fix it, and say in at most four lines what a CFO would have caught.

**Filling gaps:**

| Missing | Use | Say |
|---|---|---|
| Adoption, when the result was measured only on people using the tool | 75% | Placeholder. Give the break-even adoption beside it. |
| Adoption, when the result is a rate clearly measured across every case in the pilot, such as no-shows per booking | No adoption cut, because non-use is already in the average. Run the script with `--adoption 1`. | "High is the pilot result as measured. Base assumes three quarters of it holds." |
| Hourly cost | Full employer cost (wage plus benefits and taxes) from a source you opened. If you can't browse, show the break-even hourly cost instead. | Not the customer's figure |
| One-off cost | Leave it open | The highest one-off cost that still pays back in 12 months in the base case |

## Steps

1. **Check what the numbers really count.** Only work that people do by hand today can be saved. If a total may include automatic work (claims, orders, messages), say so, calculate with the full number for now, and show how low the manual share can go before the base case loses money.
   - Extra activity counts only at its margin, not its revenue, and only if someone pays for it and there is capacity to deliver it. For money per case instead of time, use the script's `--value-per-unit`.
   - Check that before and after are comparable: same people, same kind of work, a normal month.
2. **State the problem in money:** baseline time × volume × hourly cost.
3. **State the pilot result exactly as measured.** If it missed its target, say so on the page. Finance will find it, and your champion shouldn't be the one surprised.
4. **Calculate three scenarios.** Run [scripts/business_case.py](scripts/business_case.py) (usage is at the top of the file). If you can't run code, use the formulas below and show each line.
5. **Say whether the value is cash or capacity.** Freed time becomes cash only through less overtime, less outside staff, fewer hires or more paid work. Name who has to make that happen.
6. **Find the break-even:** the lowest adoption, and the lowest saving, that still cover the yearly cost.
7. **List risks** with an owner or a check date.
8. **Ask for one decision, with a date.** With a weak result, still calculate the full rollout, because finance will. Then ask for a smaller step at the user's own price: fewer teams, or a checkpoint with a way out. A discount or a new pricing model is the seller's decision, so offer it only under **Not for the page**, with the price per handled unit at which the base case breaks even.
9. **Recalculate every figure on the page** from the inputs shown there. If a rounded input gives a different result, show the unrounded one.

## Formulas

- **Annual value** = minutes saved ÷ 60 × hourly cost × yearly volume × adoption
- **Net annual value** = annual value − yearly cost
- **First-year net** = net annual value − one-off cost
- **Payback in months** = one-off cost ÷ net annual value × 12. If net value is zero or less, write "does not pay back". If one-off costs are unknown, write "not known yet".
- **Break-even minutes per unit** = yearly cost ÷ (volume × adoption × hourly cost) × 60
- **Break-even adoption** = yearly cost ÷ annual value at 100% adoption

| Scenario | Effect | Adoption |
|---|---|---|
| Low | Half the pilot result | Two thirds of plan |
| Base | Pilot result | Plan |
| High | Pilot result | 100% |

With no adoption cut: Low is half the pilot effect, Base three quarters, High the full effect as measured. Say in the first lines what the result is worth as measured, so nobody has to find it in the last column.

Use the customer's own scenarios if they have them. Never drop a low case that loses money. It's the first thing a CFO will work out alone.

## Output

**Decision requested:** what, by when

**In short:** four lines, with the cost of the problem today, the base case, the low case, and cash or capacity

| | Low | Base | High |
|---|---|---|---|
| Annual value | | | |
| Yearly cost | | | |
| **Net annual value** | | | |
| One-off cost | | | |
| First-year net | | | |
| **Payback (months)** | | | |

- **Break-even:** one number a manager can check after go-live
- **How we got there:** each formula with numbers and source, one line each
- **What the pilot showed:** result, dates, size, and the target if there was one
- **Not counted:** benefits without a measured value
- **Risks:** at most four, each with who checks it and when
- **Assumptions:** every number that isn't measured or the customer's own

If the user asked a direct question or something must be settled before the page is sent, answer that first in at most three lines. Then write the page so it can be forwarded as it is. Mark proposed dates, owners and reviews "(proposed)". Write sums so the last number is the total: "300 hours × CHF 110 = CHF 33,000; total CHF 142,000". Use a [bracket] only for a name or date the user must supply, and list those once under **Not for the page**, along with the one input to get first and the two questions the CFO is most likely to ask, with answers. Keep the page under 450 words and the advice under 130, tables included.

## Example (fictional)

**Input:** "Pilot: AI cut invoice checks from 10 to 7 minutes. 50,000 a year, all by hand, EUR 40 an hour. Licence EUR 45k a year, setup EUR 12k. They plan on 80% adoption."

**Output (shortened):**

| | Low | Base | High |
|---|---|---|---|
| Annual value | EUR 26,667 | EUR 80,000 | EUR 100,000 |
| Yearly cost | EUR 45,000 | EUR 45,000 | EUR 45,000 |
| **Net annual value** | −EUR 18,333 | EUR 35,000 | EUR 55,000 |
| One-off cost | EUR 12,000 | EUR 12,000 | EUR 12,000 |
| First-year net | −EUR 30,333 | EUR 23,000 | EUR 43,000 |
| **Payback (months)** | Does not pay back | 4.1 | 2.6 |

- **Break-even:** 45% adoption at the full pilot effect.
- **How we got there (base):** 3 ÷ 60 × EUR 40 × 50,000 × 80% = EUR 80,000
- **Cash or capacity:** 2,000 hours of capacity. It becomes cash if the finance team drops its temporary staff.

## Rules

- Don't ask for personal data, and don't repeat any the user includes, such as names, contact details or patient information. Write the role instead.
- Write owners as roles ("head of claims"), not as empty brackets. Never let an invented date or name pass as agreed.
- Use the customer's numbers. An outside figure needs a source you opened, or the label "unverified".
- Claim only what the pilot measured. An unproven health or quality claim gives finance a reason to doubt the rest.
- Call the scenarios scenarios. A business case is not a guarantee.

---

Part of the [Pilot to Contract skills library](https://github.com/kgorobinska/pilot-to-contract-skills) by Oksana Meier. CC BY 4.0.
