f = open('demo.txt','w')
f.write('hello,sai Teja')
f.close()

f = open('demo.txt','r')
data = f.read()
print(data)
f.close()

f = open('demo.txt','a')
f.write("\n welcome to python")
f.close()

with open('demo.txt','r') as f:
    data = f.read()
    print(data)

with open('demo.txt','r') as f:
    data = f.readlines()
    count = len(data)
    print('number of lines:',count)

for i in range(1,101):
    if i >=25 and i <=50:
        print(i)


# ==========================================
# ERROR HANDLING - 4 PROGRAMS
# ==========================================
 
# Program 1: Handle division by zero
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Result:", a / b)
 
except ZeroDivisionError:
    print("Cannot divide by zero")
 
 
# Program 2: Handle invalid input
try:
    num = int(input("\nEnter a number: "))
    print("Number:", num)
 
except ValueError:
    print("Please enter a valid number")
 
 
# Program 3: Handle multiple exceptions
try:
    num = int(input("\nEnter a number: "))
    result = 100 / num
    print("Result:", result)
 
except ValueError:
    print("Invalid input")
 
except ZeroDivisionError:
    print("Cannot divide by zero")
 
 
# Program 4: Use try, except, else and finally
try:
    num = int(input("\nEnter a number: "))
    print("Number:", num)
 
except ValueError:
    print("Invalid input")
 
else:
    print("Program executed successfully")
 
finally:
    print("Execution completed")
























































































































