---
name: pilot-success-criteria
description: Turns an AI pilot into a one-page charter with a baseline, measurable targets, checkpoints, a price and a conversion trigger agreed before it starts, and rescues pilots that are already running without them. Use whenever someone is planning, pricing, extending or rescuing a pilot, trial or proof of concept, when a customer wants to try before buying or asks for more free time, or when pilots don't turn into contracts. Not for proving value after a pilot ends, and not for website or A/B tests.
license: CC-BY-4.0
---

# Pilot success criteria

Write the charter both sides sign, built around one sentence: **"If we reach X by date N, we sign Y at price Z."** Without that sentence, a good pilot ends in another meeting.

*Pilot to Contract map, stage 05: design the pilot.*

## What good looks like

The buyer could hand the charter to finance without explaining it. The target comes from the price, the number can't be gamed, and nobody can argue afterwards about whether it worked. The user knows what to send, to whom, today.

## Inputs

1. Use case, users and sites
2. What is measured today, and where the data sits
3. Length, full contract scope and price
4. Who will sign, and whether the buyer is a public body

If the request answers most of these, draft now and put open questions at the end. Ask first, with at most three questions, only when you can't tell what the pilot is for.

- **Pilot already running?** Read [references/rescue-a-running-pilot.md](references/rescue-a-running-pilot.md) first. The order of work is different. If you can't open the file, ask the user to paste it.
- **Given an existing charter to check?** Test it against the steps below, return the corrected charter, and say in at most four lines what would have gone wrong.

## Steps

1. **Pick one primary metric** the budget owner cares about. Ask: could the AI improve this number without helping anyone? An AI that answers every call ends missed calls, but not the callers' problems. If so, measure the result instead (problem solved, no second contact), and count people who gave up as failures. Among honest metrics, take the one that today's systems already record and that shows up within the pilot. A better metric that needs two systems joined, or that arrives after the pilot, belongs under supporting metrics.
2. **Set the baseline** from the customer's own data, with source and date. Look for past data first, because system logs often hold it and that saves pilot weeks. With none, measure before the AI is switched on, ideally before the paid weeks start. The AI needs enough weeks of normal use to be judged.
3. **Work the target back from the price.** Another customer's result is not a target. It makes a good outcome look like failure.
   - Units that must be gained = yearly price ÷ value of one unit. Then divide by yearly volume to get the change per case.
   - Time example: EUR 40,000 ÷ EUR 80 an hour = 500 hours. Over 7,500 letters a year, that is 4 minutes each.
   - If a number is missing, never leave a bare formula. Work the sum through with a round figure labelled "example only", so the reader sees what the target could look like, and make the real figure the question for finance: "What is an hour, or a kept appointment, worth to you?" In the charter, the target is then "[N, for example 4 minutes less], signed by [date]".
   - When the sum multiplies time per case by volume, use the average, not the median. A median can improve while the hours don't.
   - If the budget owner cares about something the product can't move alone, such as admissions, report it without a target.
   - Check the answer against the baseline. If the price needs a 70% improvement, say now that the price or scope is wrong.
   - With no baseline yet, sign the method and the date for fixing the target. That date falls before anyone sees AI results.
4. **Check the pilot can show it.** Enough cases, weeks and typical users to tell a real change from a normal swing. If not, say so, and lengthen it or change the metric. Compare with how much the number moved from month to month before the pilot.
5. **Add adoption and guardrails.** The customer sets safety limits and decides who can stop the pilot. Offer the topics and how they are checked, such as 20 outputs a week reviewed by a named role. Leave the limits to them. If the product might need clearance for this use, make written confirmation of its status a condition for starting that part.
6. **Set three checkpoints** with dates and an owner on each side. With no start date, propose one and say so. Start the contract paperwork at the middle one, because approval often takes longer than the pilot.
7. **Write the conversion trigger** with metric, target, date, scope, price and "no guardrail hit".
   - A public buyer often can't promise to sign. Write what it can promise: "[customer] starts the purchasing procedure for [scope] by [date], with [price] in the budget request." Ask procurement now which procedure applies to the full contract value, and whether running the pilot affects your right to bid.
8. **Write the exit.** Define "narrowly missed" as a share of the planned change, for example at least 80% of it. That works even before the target is fixed. Allow one paid extension at most, with the same target.
9. **Get the budget owner to sign.** If a contact says that isn't needed, give the user words to ask again. If the answer is still no, run it as a small trial and keep the contract out of the forecast.

## Output

Start with your decision on what the user asked, and the one or two things you changed, with the reason. Then:

| Item | Content |
|---|---|
| Use case and users | |
| Primary metric | Baseline (source, date) → target, and why that target |
| Supporting metrics | Two at most |
| Adoption | |
| Guardrails | Topics; limits set by [customer role] |
| Measurement | Method, data source, who |
| Checkpoints | Date, decision, owners |
| **Conversion trigger** | |
| Exit | Missed / narrowly missed / guardrail hit |
| Pilot price | |
| Signatures | Roles on both sides, including the budget owner |

Propose a value wherever a sensible one exists and mark it "(proposed)". Use a [bracket] only for facts that only the customer has. A charter full of brackets hands the work back to the user.

Then:
- **Get these first:** the open facts, most important first, four at most, each with who has it
- **Message to send now:** short, one ask. It names the pilot price if there is one, and asks for the number that the target depends on.

Keep the whole reply under 650 words, tables included.

## Example (fictional)

**Input:** "8-week pilot of AI that drafts patient letters. Clinic Brennerhof, private, 9 doctors, 7,500 letters a year. Their logs show 12 minutes per letter in March. A doctor's hour costs them EUR 80. EUR 40k a year if it works. Start 4 May."

**Output (shortened):**

| Item | Content |
|---|---|
| Primary metric | Average minutes per letter, including corrections: 12 (system log, March) → 8. EUR 40,000 ÷ EUR 80 = 500 hours, or 4 minutes on each of 7,500 letters. |
| Adoption | 7 of 9 doctors use it weekly from week 3 (proposed) |
| **Conversion trigger** | "If the average reaches 8 minutes over weeks 5 to 8, ending 28 June, and no guardrail has been hit, Clinic Brennerhof signs a 12-month contract for 9 doctors at EUR 40,000 by 10 July." |
| Exit | Missed: access ends 28 June. Narrowly missed (at least 80% of the planned 4 minutes, so 8.8 or better): one paid extension of 4 weeks. Guardrail hit: use pauses and the medical lead decides. |

## Rules

- Don't ask for personal data, and don't repeat any the user includes, such as names, contact details or patient information. Write the role instead.
- Never promise a result from another customer or a study.
- Keep pilots time-boxed. An open-ended pilot is a free service.
- Suggest a paid pilot, credited against the contract. The full price, scaled to length and size, is a fair start. A budget line usually means a real owner. If a price is already agreed, keep it.
- Report individual staff data at group level only.
- Mark assumptions about regulatory status or data use, and say who confirms them.

## Final check

Recalculate every number and date. Check that no step falls on a weekend or a holiday period when the people needed are away. Then read the trigger as the buyer's lawyer and as your own sales lead: could either claim it means something else?

---

Part of the [Pilot to Contract skills library](https://github.com/kgorobinska/pilot-to-contract-skills) by Oksana Meier. CC BY 4.0.
