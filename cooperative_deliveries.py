# Daily pear deliveries at a fruit cooperative in Lleida
# Calculates the totals a cooperative needs to plan workers and cold rooms.

import statistics

# 1. Data: today's deliveries in kg
deliveries = [850, 1200, 430, 1500, 980, 320]

# 2. Calculations
total = 0
count_small = 0  # deliveries under 500 kg

for d in deliveries:
    total = total + d
    if d < 500:
        count_small = count_small + 1

# 3. Report
print("Deliveries:", len(deliveries))
print("Total:", total, "kg")
print("Average:", statistics.mean(deliveries), "kg")
print("Biggest:", max(deliveries), "kg")
print("Smallest:", min(deliveries), "kg")
print("Small deliveries:", count_small)
