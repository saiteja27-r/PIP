# functions
# by using the function finding given number is even or odd
def check():
    n = int(input("Enter a number: "))

    if n % 2 == 0:
        print("Even number")
    else:
        print("Odd number")

check()

# Create an employee salary calculator using functions.
def calculate_salary(name, basic_salary):
 
    bonus = basic_salary * 0.10
 
    total_salary = basic_salary + bonus
 
    if total_salary >= 30000:
        status = "High Salary"
    else:
        status = "Normal Salary"
 
    return total_salary, status
 
 
# Employee Details
employee_name = "saiteja"
basic_salary = 25000
 
# Function Call
salary, status = calculate_salary(
    employee_name,
    basic_salary
)
 
print("Employee Name:", employee_name)
print("Basic Salary:", basic_salary)
print("Final Salary:", salary)
print("Salary Status:", status)

# finding the greater and smaller numbers 
def gre_low(a,b):
    if a > b:
        print('A is greater then the B')
    else:
        print('B is greater then the A')
gre_low(3,2)

