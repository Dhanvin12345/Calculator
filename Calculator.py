def add(x,y):
    return x + y

def sub(x,y):
    return x - y

def mul(x,y):
    return x * y

def div(x,y):
    return x / y

print("Select operation")
print("1.add")
print("2.subtract")
print("3.multiply")
print("4.division")

while True:
    choice = input("Enter choice")
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == "1":
           print(num1, "+" ,num2, "=" ,add(num1, num2))
    elif choice == "2":
           print(num1, "-" ,num2, "=" ,sub(num1, num2))
    elif choice == "3":
           print(num1, "*" ,num2, "=" ,mul(num1, num2))
    elif choice == "4":
           print(num1, "/" ,num2, "=" ,div(num1, num2))
    else:
         print("Invalid Input")

    nc = input("Lets do next calculation? (yes/no): ")
    if nc == 'no':
         break