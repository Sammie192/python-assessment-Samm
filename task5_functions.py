# Built-in Functions

numbers = [10, 5, 20, 15]

print("Length:", len(numbers))
print("Maximum:", max(numbers))
print("Sorted:", sorted(numbers))


# Function to calculate area

def calculate_area(length, width):
    area = length * width
    return area

result = calculate_area(10, 5)
print("\nArea =", result)


# Function with default parameter

def greet(name="Student"):
    print("Hello", name)

greet()
greet("Samuel")


# Function using *args

def add_numbers(*numbers):
    total = sum(numbers)
    return total

print("\nTotal =", add_numbers(5, 10, 15, 20))


# Lambda Function

numbers = [1, 2, 3, 4, 5]

square = list(map(lambda x: x * x, numbers))

print("\nSquared Numbers:", square)


# Global and Local Variables

message = "Welcome"

def show_message():
    global message
    message = "Hello Python"
    print("Inside Function:", message)

show_message()

print("Outside Function:", message)



