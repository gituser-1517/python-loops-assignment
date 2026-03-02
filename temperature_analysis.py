# Name: ELANGOVAN G
# Assignment: Python Loops & Automation - Subjective Question

print("===== Task 1: Find Maximum and Minimum =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
lowest = temperatures[0]
highest = temperatures[0]

# Loop to find lower temperature

for i in temperatures:
    if i < lowest:
        lowest = i

# Loop to find higher temperature

for i in temperatures:
    if i > highest:
        highest = i


print("Highest Temperature:", highest,"°C")
print("Lowest Temperature:", lowest,"°C")





print("\n===== Task 2: Count Hot Days =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
count = 0

for i in temperatures:
    if i <= 30:
        continue   # Skip days 30°C or below
    
    count += 1    # Only runs for temp > 30

print("Hot Days (>30°C):", count)





print("\n===== Task 3: Alert System =====")
temperatures = [28, 32, 35, 40, 31, 33, 30]
count=0
day=0

for i in temperatures:
    day+=1
    if i > 30:
        if i >=40:
            print("Alert! Extreme temperature 40°C detected on Day",day)
            break
        count+=1
        
print("Hot Days before alert:",count)
