"""
Python Programming Lab – Lab 01
Student Name : Bibek Yadav
Lab Title    : Introduction to Python Basics
"""

# 1. BASIC DATA TYPES
# ---------------------------------------

a = 10                 # int
b = 99.99              # float
c = 3 + 4j             # complex
s = "python"           # string
l = [4, 5, 6]          # list
t = (1, 2, 3)          # tuple
j = {1, 2, 3}          # set
i = True               # boolean
data = {"Name": "Bibek Yadav", "id": 6}  # dictionary

# 2. LOOP THROUGH LIST
# ---------------------------------------

print("Elements of list:")
for item in l:
    print(item)

# 3. RANGE FUNCTION
# ---------------------------------------

print("\nEven numbers from 0 to 8:")
for num in range(0, 10, 2):
    print(num)

# 4. TYPE CHECKING
# ---------------------------------------

print("\nData Types:")
print(type(a))
print(type(b))
print(type(data))
print(type(t))

# 5. INPUT FUNCTION
# ---------------------------------------

name = input("\nEnter your name: ")
print(f"Hello {name}")

# 6. TYPE CASTING
# ---------------------------------------

x = input("\nEnter a number: ")
y = input("Enter another number: ")
print("Without type casting (string):", x + y)

m = int(input("Enter a number: "))
n = int(input("Enter another number: "))
print("With type casting (int):", m + n)

# 7. FUNCTION EXAMPLE
# ---------------------------------------

def area_rectangle(length, breadth):
    """
    This function calculates the area of a rectangle
    """
    return length * breadth

print("\nArea of rectangle:", area_rectangle(4, 5))
