def calculator(num1,num2,op):
    if op == "add":
        return num1 + num2
    elif op == "sub":
        return num1 - num2
    elif op == "multi":
        return num1 * num2
    elif op == "div":
        return num1 % num2
    elif op == "power":
        return num1 ** num2

def main():
    num1 = int(input("What's num1: "))
    num2 = int(input("What's num2: "))
    op = input("enter operation to do: ")
    out = calculator(num1, num2, op)
    print("The result of",op, ":", out)

if __name__ == "__main__":
    main()
