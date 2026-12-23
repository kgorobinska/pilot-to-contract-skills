#!/usr/bin/env python3
"""Calculate low, base and high scenarios for a pilot business case.

Usage:
  python3 business_case.py --minutes-saved 3 --hourly-cost 40 --volume 50000 \
      --adoption 0.8 --yearly-cost 45000 --one-off-cost 12000 \
      --baseline-minutes 10 --currency EUR

--volume         units of work done by hand per year. For time saved per person
                 per day, use people x working days.
--adoption       planned share of that volume, from 0 to 1
--one-off-cost   leave out if unknown; payback is then "not known yet"
--low-effect     share of the pilot effect in the low case (default 0.5)
--low-adoption   adoption in the low case (default two thirds of --adoption, or
                 100% when --adoption is 1, because non-use is already counted)

For money per case instead of time (extra margin, avoided cost):
  python3 business_case.py --value-per-unit 4.2 --volume 90000 --adoption 1 \
      --yearly-cost 174000 --one-off-cost 77000 --currency AUD

Before a pilot, when no saving has been measured:
  python3 business_case.py --break-even-only --hourly-cost 40 --volume 50000 \
      --yearly-cost 45000 --baseline-minutes 10 --currency EUR

Prints a Markdown table and the break-even points. Needs only Python 3.
"""
import argparse


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--break-even-only", action="store_true")
    p.add_argument("--minutes-saved", type=float)
    p.add_argument("--hourly-cost", type=float)
    p.add_argument("--value-per-unit", type=float)
    p.add_argument("--volume", type=float, required=True)
    p.add_argument("--adoption", type=float)
    p.add_argument("--yearly-cost", type=float, required=True)
    p.add_argument("--one-off-cost", type=float)
    p.add_argument("--baseline-minutes", type=float)
    p.add_argument("--low-effect", type=float, default=0.5)
    p.add_argument("--low-adoption", type=float)
    p.add_argument("--currency", default="")
    a = p.parse_args()

    by_value = a.value_per_unit is not None
    if by_value:
        if a.break_even_only or a.minutes_saved is not None:
            p.error("--value-per-unit replaces --minutes-saved and can't be combined")
        # One "hour" worth the unit value lets the same formulas apply.
        a.minutes_saved, a.hourly_cost = 60.0, a.value_per_unit
    if a.hourly_cost is None:
        p.error("--hourly-cost is needed unless --value-per-unit is set")
    if min(a.hourly_cost, a.volume) <= 0:
        p.error("--hourly-cost and --volume must be above 0")
    if a.break_even_only:
        print("| Adoption | Minutes to save per unit | Share of today's time |\n|---|---|---|")
        for adoption in (1.0, 0.75, 0.5):
            need = a.yearly_cost / (a.volume * adoption * a.hourly_cost) * 60
            share = f"{need / a.baseline_minutes:.1%}" if a.baseline_minutes else "Not known"
            print(f"| {adoption:.0%} | {need:.2f} | {share} |")
        print(f"\nHours to release a year: {a.yearly_cost / a.hourly_cost:,.0f}")
        return
    if a.minutes_saved is None or a.adoption is None:
        p.error("--minutes-saved and --adoption are needed unless --break-even-only is set")
    if not 0 < a.adoption <= 1:
        p.error("--adoption must be above 0 and at most 1, for example 0.75")
    if a.minutes_saved <= 0:
        p.error("--minutes-saved must be above 0")

    low_adoption = a.low_adoption if a.low_adoption is not None else (
        1.0 if a.adoption == 1 else a.adoption * 2 / 3)

    def money(x):
        sign = "-" if round(x) < 0 else ""
        return f"{sign}{a.currency} {abs(x):,.0f}".replace("- ", "-").strip()

    scenarios = [
        ("Low", a.minutes_saved * a.low_effect, low_adoption),
        ("Base", a.minutes_saved, a.adoption),
        ("High", a.minutes_saved, 1.0),
    ]
    if a.adoption == 1:
        scenarios = [scenarios[0], ("Base (3/4 of effect)", a.minutes_saved * 0.75, 1.0),
                     ("High (as measured)", a.minutes_saved, 1.0)]
    rows = {k: [] for k in ("Minutes saved per unit", "Adoption", "Hours released",
                            "Annual value", "Yearly cost", "Net annual value",
                            "One-off cost", "First-year net", "Payback (months)")}
    for _, minutes, adoption in scenarios:
        hours = minutes / 60 * a.volume * adoption
        value = hours * a.hourly_cost
        net = value - a.yearly_cost
        if net <= 0:
            payback = "Does not pay back"
        elif a.one_off_cost is None:
            payback = "Not known yet"
        else:
            payback = f"{a.one_off_cost / net * 12:.1f}"
        rows["Minutes saved per unit"].append(f"{minutes:g}")
        rows["Adoption"].append(f"{adoption:.1%}".replace(".0%", "%"))
        rows["Hours released"].append(f"{hours:,.0f}")
        rows["Annual value"].append(money(value))
        rows["Yearly cost"].append(money(a.yearly_cost))
        rows["Net annual value"].append(money(net))
        rows["One-off cost"].append("Not known yet" if a.one_off_cost is None
                                    else money(a.one_off_cost))
        rows["First-year net"].append("Not known yet" if a.one_off_cost is None
                                      else money(net - a.one_off_cost))
        rows["Payback (months)"].append(payback)

    if by_value:
        del rows["Minutes saved per unit"], rows["Hours released"]
    print("| | " + " | ".join(name for name, _, _ in scenarios) + " |\n|---|---|---|---|")
    for name, cells in rows.items():
        print(f"| {name} | " + " | ".join(cells) + " |")

    full = a.minutes_saved / 60 * a.volume * a.hourly_cost
    even_adoption = a.yearly_cost / full
    print("\nBreak-even on yearly cost:")
    if even_adoption <= 1:
        print(f"- At the full pilot effect: {even_adoption:.0%} adoption")
    else:
        print("- At the full pilot effect: not reached, even at 100% adoption")
    if by_value:
        even_value = a.yearly_cost / (a.volume * a.adoption)
        print(f"- At {a.adoption:.0%} adoption: {a.currency} {even_value:,.2f} value per unit")
        return
    even_minutes = a.yearly_cost / (a.volume * a.adoption * a.hourly_cost) * 60
    print(f"- At {a.adoption:.0%} adoption: {even_minutes:.1f} minutes saved per unit")
    even_rate = a.yearly_cost / (a.minutes_saved / 60 * a.volume * a.adoption)
    print(f"- At {a.adoption:.0%} adoption and the full effect: "
          f"{money(even_rate)} an hour")
    print(f"- Highest price per handled unit that breaks even: "
          f"{a.currency} {a.minutes_saved / 60 * a.hourly_cost:,.2f}")
    base_net = a.minutes_saved / 60 * a.volume * a.adoption * a.hourly_cost - a.yearly_cost
    if a.one_off_cost is None and base_net > 0:
        print(f"- One-off cost that still pays back in 12 months (base): {money(base_net)}")
    if a.baseline_minutes:
        print(f"\nCost of the work today: "
              f"{money(a.baseline_minutes / 60 * a.volume * a.hourly_cost)} a year")


if __name__ == "__main__":
    main()
