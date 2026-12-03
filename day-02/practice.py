import numpy as np
# 1st question
a = np.arange(1,21)
print(a)
# 2nd question
print(a[a%2==0])
# 3rd question
print("Sum: ", np.sum(a))
print("Mean: ", np.mean(a))
print("Median: ", np.median(a))
# 4th question
print("Max: ", np.max(a))
print("Min: ", np.min(a))
# 5th question
print(a[::-1])
# 6th question
b = np.arange(1,10)
matrix = b.reshape(3,3)
print(matrix)
# 7th question
c = np.zeros(10)
d = np.ones(10)
print(c)
print(d)
e = np.concatenate((c,d))
print(e)
# 8th question
f = np.array([20,30,40,50,60,75,85,95])
print(f[f>15])
# 9th question
print(f*5)
# 10th question
print("Standard Deviation: ", np.std(f))
