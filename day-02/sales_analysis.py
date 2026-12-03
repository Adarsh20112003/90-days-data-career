import numpy as np

days = np.array([
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
])

sales = np.array([
    1200, 1500, 1100, 1800, 2200, 3000, 2700
])

print("WEEKLY SALES ANALYSIS")
print("-" * 35)

print("Total Sales:", np.sum(sales))
print("Average Sales:", round(np.mean(sales), 2))
print("Median Sales:", np.median(sales))
print("Highest Sales:", np.max(sales))
print("Lowest Sales:", np.min(sales))

print("Best Performing Day:",
      days[np.argmax(sales)])

print("Worst Performing Day:",
      days[np.argmin(sales)])

print("Days With Above Average Sales:",
      days[sales > np.mean(sales)])

print("Sales Standard Deviation:",
      round(np.std(sales), 2))

print("Weekend Sales:", np.sum(sales[-2:]))