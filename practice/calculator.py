x = int(input("What's x? "))
y = int(input("What's y? "))
op = input("Enter operation: " )



if op == "add":
    print("The sum of x and y =", x + y)
elif op == "sub":
    print("The difference of x and y =", x - y)
elif op == "div":
    print("The quotient of x and y =", x // y)
elif op == "multi":
    print("The product of x and y =", x * y)
elif op == "powers":
    print("The exponent of x and y =", x ** x)
else:
    print("operation not identified")
