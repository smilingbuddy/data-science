import numpy as np
marks = np.array([[85, 90, 78, 92, 88], [12, 11, 10, 9, 8], [31, 29, 30, 28, 27], [133, 145, 120, 150, 140]])
print(marks[2,1])  # Accessing the element in the 3rd row and 2nd column
print(marks[:, 2])  # Accessing all rows and the first two columns
print(marks[1, :])  # Accessing the second row and all columns
print(marks[0:2, 1:4])  # Accessing the first two rows and columns 2 to 4

temps = np.array([22.1, 24.3, 19.8, 25.0])
first_two = temps[:2]
first_two[0] = 99.0
print(temps)

safe = temps[:2].copy()
safe[0] = 0.0

print(safe)
print(first_two)


names = np.array(["Sita", "Ram", "Gita", "Hari", "MD"])
maths = np.array([78, 64, 88, 45, 95])

print(names[maths >= 70])
print((maths >= 40).all(), (maths >= 90).any())
print(np.count_nonzero(maths < 50), (maths < 50).sum())

temp = np.array([22.1, 24.3, 19.8, 25.0, 23.4, 21.7, 20.9])
hot = temp > 23
print(hot)
print(temp[hot])
print(temp[temp < 21])

maths = np.array([78, 64, 88, 45, 32])
result = np.where(maths >= 40, "Pass", "Fail")
print(result)

capped = np.where(maths > 85, 85, maths)
print(capped)

print(np.where(maths < 50))     # positions only
