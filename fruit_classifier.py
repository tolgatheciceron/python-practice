weights = [180 , 95 , 210 , 120 , 60 , 150]

def classify(weight):
    if weight >= 150:
        return "Class A"
    elif weight >= 100:
        return "Class B"
    else: 
        return "Discard"

count_a = 0
count_b = 0
discard = 0

for weight in weights:
    result = classify(weight)
    print(result)
    if result == "Class A":
        count_a = count_a + 1 
    elif result == "Class B":
        count_b = count_b + 1
    else: 
        discard = discard + 1

print("Class A count:", count_a, "Class B count:", count_b, "Discard:", discard,)
