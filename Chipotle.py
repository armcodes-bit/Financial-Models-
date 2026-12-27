"""Chipotle 2027 scenario model (estimates, not a forecast from Chipotle).
Supply = company-owned restaurants. Demand = customer transactions."""

# --- Inputs from company reports ---
START_2026 = 4042              # company-owned, end of 2025 (4,056 total - 14 partner)
END_SEP_2026 = 4271            # derived from reported openings and closures
OPENINGS_2026 = 350            # expected company-owned openings
OPENED_SO_FAR = 49 + 100 + 84  # Q1-Q3 2026

# --- My assumptions (change these) ---
REVENUE_2026 = 12.9e9          # estimate: Q4 2026 not yet reported
OPENINGS_2027 = 350            # midpoint of 340-360 guidance
NEW_STORE_DRAG = 0.01          # new stores pull about 1% from the average

# scenario: (transaction growth, average check growth)
SCENARIOS = {
    "Bear": (-0.015, 0.015),
    "Base": (0.010, 0.025),
    "Bull": (0.025, 0.035),
}

end_2026 = END_SEP_2026 + (OPENINGS_2026 - OPENED_SO_FAR)
end_2027 = end_2026 + OPENINGS_2027      # ignores closures
avg_2026 = (START_2026 + end_2026) / 2
avg_2027 = (end_2026 + end_2027) / 2
sales_per_store = REVENUE_2026 / avg_2026

print(f"SUPPLY: restaurants at end of 2026: {end_2026:,}, end of 2027: {end_2027:,}")
print(f"Average open in 2027: {avg_2027:,.0f} ({avg_2027 / avg_2026 - 1:+.1%})\n")

print(f"{'Scenario':<10}{'Demand growth':>15}{'Revenue 2027':>15}{'Growth':>9}")
for name, (traffic, check) in SCENARIOS.items():
    demand_growth = (avg_2027 / avg_2026) * (1 + traffic) * (1 - NEW_STORE_DRAG) - 1
    revenue = (avg_2027 * sales_per_store * (1 + traffic)
               * (1 + check) * (1 - NEW_STORE_DRAG))
    print(f"{name:<10}{demand_growth:>15.1%}{revenue / 1e9:>13.2f}B"
          f"{revenue / REVENUE_2026 - 1:>9.1%}")
