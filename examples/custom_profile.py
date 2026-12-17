"""Build and save a budget front under the explicit Lin-DP premise."""
from prefix_fronts import build_budget_front, parse_profile, write_front

profile = parse_profile("0, 0, 1/2, 2")
front = build_budget_front(profile, assume_lin_dp=True, with_witnesses=True)
write_front(front, "budget.json")

print(f"complete: {front.complete}")
print(f"assumptions: {front.assumptions}")
