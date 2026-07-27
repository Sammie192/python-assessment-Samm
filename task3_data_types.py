# Integer
age = 21
print("Age:", age)
print("Type:", type(age))

# Float
price = 150.50
print("\nprice:", price)
print("price + 50 = ", price + 50)

# Boolean
is_student = True

if is_student:
    print("\nThe person is a student.")


# String
first_name = "Samuel"
last_name = "Mungai"

full_name = first_name + " " + last_name

print("\nFull Name:", full_name)
print("First 3 letters:", full_name[:3])
print("Length:", len(full_name))


# List
fruits = ["Apple", "Banana", "Orange", "Mango", "Grapes"]

fruits.append("Pineapple")
fruits.remove("Banana")

print("\nFruits:", fruits)
print("First fruit:", fruits[0])


# Tuple
colours = ("Red", "Blue", "Green")

try:
    colours[0] = "Black"
except TypeError:
    print("\nTuples cannot be changed.")

    
   # Set
numbers = {1, 2, 2, 3, 4, 4, 5}

print("\nSet:", numbers)


# Dictionary
student = {
    "name": "Samuel",
    "age": 21,
    "course": "Computer Science"
}

print("\nStudent Name:", student["name"])

student["gender"] = "Male"

del student["age"]

print(student)


# Type Casting
number = 100

print("\nInteger:", number)

number_float = float(number)
print("Float:", number_float)

number_string = str(number)
print("String:", number_string)

decimal = 45.8
whole = int(decimal)

print("Converted Integer:", whole)