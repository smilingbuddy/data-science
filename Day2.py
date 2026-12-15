a = 0.1
b = 0.2
c = a + b
print("The value of c is:", round(c, 1))

total = 1000
is_member = True
print(total >= 2000 or is_member)
print(total >= 2000 and is_member)
print(not is_member)

customer = "John"
amount = 500
print(f"Dear {customer}, your bill is Rs {amount:,.3f}")
print(f"{customer} bought {3 * 2} plates")
print(f"Share: {0.4567:.1%}")

name = "Pokhara"
print(name[0], name[-1], name[1:4], name[2:], name[:3], name[::2], name[::-1])

name2 = "Injamam"
print(name2[0])
print(name2[1])
print(name2[2])
print(name2[3])
print(name2[4])
print(name2[5])
print(name2[6])
print(name2[-1])
print(name2[-2])
print(name2[-3])
print(name2[-4])
print(name2[-5])
print(name2[-6])
print(name2[-7])
print(name2[-2:])
print(name2[0:3])
print(name2[::-2])


name = input("Enter your name: ")
cups = int(input("Enter the number of cups: "))
print(f"{name} owes Rs {cups * 30}")

marks = int(input("Enter your marks: "))
if marks >= 90:
    grade = "A+"
elif marks >= 80:
    grade = "A" 
elif marks >= 70:
    grade = "B+"
elif marks >= 60:
    grade = "B"
else:
    grade = "C"
print(f"Marks {marks}: Grade {grade}")


dail_sales = [100, 200, 300, 400, 500]

total = 0
for sale in dail_sales:
    total += sale
print("Weekly total: Rs", total)  
print("Average/day: Rs" , total / len(dail_sales))  
