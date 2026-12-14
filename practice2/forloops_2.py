def addition(num1,num2):
    total = 0
    for i in range(min(num1, num2), max(num1, num2) + 1):
        total += i
    return total

def main():
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    add = addition(num1, num2)
    print(add)
        

if __name__ == "__main__":
    main()
