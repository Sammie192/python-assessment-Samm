# Student Grade Classification

marks = int(input("Enter student marks: "))

if marks >= 70:
    print("Grade: A")
elif marks >= 60:
    print("Grade: B")
elif marks >= 50:
    print("Grade: C")
elif marks >= 40:
    print("Grade: D")
else:
    print("Grade: F")


    # For Loop

fruits = ["Apple", "Banana", "Orange", "Mango", "Grapes"]

print("\nList of Fruits:")

for fruit in fruits:
    print(fruit)


    # While Loop

print("\nEven Numbers")

number = 1

while number <= 10:
    if number % 2 == 0:
        print(number)
    number += 1


    # Break and Continue

print("\nBreak Example")

for i in range(1, 6):
    if i == 4:
        break
    print(i)

print("\nContinue Example")

for i in range(1, 6):
    if i == 3:
        continue
    print(i)


# Nested Loop

print("\n3 x 3 Multiplication Table")

for row in range(1, 4):
    for column in range(1, 4):
        print(row * column, end="\t")
    print()
    