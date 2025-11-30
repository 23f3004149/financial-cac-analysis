"""
Financial Services CAC Analysis - 2024
Generated with assistance from LLM tools (e.g., ChatGPT Codex / Jules).

Author: Vaibhav Pandey
Email: 23f3004149@ds.study.iitm.ac.in
"""

import matplotlib.pyplot as plt

# 1. Data -------------------------------------------------------------

quarters = ["Q1", "Q2", "Q3", "Q4"]
cac_values = [226.65, 226.79, 228.98, 231.03]

industry_target = 150.0

# 2. Basic calculations ----------------------------------------------

average_cac = sum(cac_values) / len(cac_values)
print(f"Average CAC (2024): {average_cac:.2f}")  # should be 228.36

# Gap vs industry benchmark
gap_vs_target = average_cac - industry_target
percent_over_target = (gap_vs_target / industry_target) * 100

print(f"Gap vs target: {gap_vs_target:.2f}")
print(f"Percent over target: {percent_over_target:.2f}%")

# Quarter-over-quarter changes
qoq_changes = []
for i in range(1, len(cac_values)):
    change = cac_values[i] - cac_values[i - 1]
    qoq_changes.append(change)

print("Quarter-over-quarter CAC changes:")
for i in range(1, len(quarters)):
    print(f"{quarters[i-1]} -> {quarters[i]}: {qoq_changes[i-1]:.2f}")

# 3. Visualization: CAC trend vs benchmark ---------------------------

plt.figure(figsize=(8, 5))
plt.plot(quarters, cac_values, marker="o", linewidth=2, label="CAC (2024)")
plt.axhline(y=industry_target, linestyle="--", linewidth=1.5, label="Industry Target (150)")
plt.axhline(y=average_cac, linestyle=":", linewidth=1.5, label=f"Average CAC (228.36)")

plt.title("Customer Acquisition Cost (CAC) - 2024 vs Industry Target")
plt.xlabel("Quarter")
plt.ylabel("CAC")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("cac_trend_vs_benchmark.png")
plt.close()

# 4. Simple synthetic channel-level dataset (optional extra insight) -

channels = ["Search Ads", "Social Ads", "Display Ads", "Email", "Affiliates"]
# Example: cost in thousands, customers acquired
channel_costs = [600, 550, 400, 150, 200]  # in thousands
channel_customers = [1800, 1500, 900, 800, 700]

channel_cac = [cost * 1000 / customers for cost, customers in zip(channel_costs, channel_customers)]

print("\nChannel-level synthetic CAC (illustrative):")
for ch, cac in zip(channels, channel_cac):
    print(f"{ch}: {cac:.2f}")

plt.figure(figsize=(8, 5))
plt.bar(channels, channel_cac)
plt.axhline(y=industry_target, linestyle="--", linewidth=1.5, label="Industry Target (150)")
plt.title("Channel-Level CAC (Synthetic Example)")
plt.ylabel("CAC")
plt.xticks(rotation=20)
plt.legend()
plt.tight_layout()
plt.savefig("channel_cac_comparison.png")
plt.close()
