import statistics

# ----- Data -----
moisture = [32, 28, 24, 19, 17, 38, 31]

# ----- Function -----
def irrigation_advice(moist):
    if moist < 20:
        return "Irrigate now"
    elif moist > 35:
        return "Too wet"
    else:
        return "OK"

# ----- Analysis -----
day = 0
irrigate_days = 0
wet_days = 0
ok_days = 0

print("--- Daily advice ---")
for moist in moisture:
    day = day + 1
    result = irrigation_advice(moist)
    print("Day", day, ":", moist, "% -", result)
    if result == "Irrigate now":
        irrigate_days = irrigate_days + 1
    elif result == "Too wet":
        wet_days = wet_days + 1
    else:
        ok_days = ok_days + 1

# ----- Report -----
print()
print("--- Summary ---")
print("Days to irrigate:", irrigate_days)
print("Average moisture:", statistics.mean(moisture), "%")
print("Driest:", min(moisture), "%")
print("Wettest:", max(moisture), "%")

print()
print("--- Water ---")
print("Fixed Plan:", len(moisture) * 10, "m3")
print("Smart Plan:", irrigate_days * 10, "m3")
print("Saved Water:", (len(moisture) * 10) - (irrigate_days * 10), "m3")
