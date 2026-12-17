"""Build and inspect an exact-delay front for a custom profile."""
from prefix_fronts import build_exact_front, parse_profile

profile = parse_profile("0, 0, 1/2, 2")
front = build_exact_front(profile, with_witnesses=True, timeout_s=60)

print(f"complete: {front.complete}")
for point in front.points:
    print(
        f"D={point.D}, size={point.size}, certified={point.certified}, "
        f"source={point.source}"
    )

print("Pareto points:")
for point in front.pareto():
    print(f"D={point.D}, size={point.size}")
